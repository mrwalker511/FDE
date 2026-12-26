# Offline tests: a mock provider stands in for Google Cloud, so these need no account,
# no credentials and no network. Run with: terraform init && terraform test

mock_provider "google" {
  mock_resource "google_service_account" {
    defaults = {
      email  = "fdekit-mcp-run@example-project.iam.gserviceaccount.com"
      member = "serviceAccount:fdekit-mcp-run@example-project.iam.gserviceaccount.com"
    }
  }
}

variables {
  project_id = "example-project"
  region     = "us-central1"
  image      = "us-central1-docker.pkg.dev/example-project/fdekit/fdekit-mcp:abc1234"
  secret_env = {
    ANTHROPIC_API_KEY = { secret = "anthropic-api-key", version = "3" }
  }
  invokers = ["user:pilot-lead@example.com"]
}

run "runs_as_its_own_service_account" {
  command = apply

  assert {
    condition     = google_cloud_run_v2_service.mcp.template[0].service_account == google_service_account.runtime.email
    error_message = "The service must run as its own account, not the default compute account."
  }
}

run "secret_access_is_per_secret_and_read_only" {
  command = apply

  assert {
    condition     = length(google_secret_manager_secret_iam_member.runtime_reads) == 1
    error_message = "Grant access only to the secrets the service uses."
  }

  assert {
    condition     = google_secret_manager_secret_iam_member.runtime_reads["anthropic-api-key"].role == "roles/secretmanager.secretAccessor"
    error_message = "The runtime only needs to read secret values."
  }

  assert {
    condition = alltrue([
      for e in google_cloud_run_v2_service.mcp.template[0].containers[0].env :
      e.value_source[0].secret_key_ref[0].version == "3"
    ])
    error_message = "The secret should be mounted at the pinned version."
  }
}

run "only_named_invokers" {
  command = apply

  assert {
    condition     = keys(google_cloud_run_v2_service_iam_member.invokers) == ["user:pilot-lead@example.com"]
    error_message = "Only the named callers should get roles/run.invoker."
  }

  assert {
    condition     = google_cloud_run_v2_service.mcp.template[0].scaling[0].max_instance_count == 2
    error_message = "Keep a ceiling on instances."
  }
}

run "rejects_latest_secret" {
  command = plan

  variables {
    secret_env = { ANTHROPIC_API_KEY = { secret = "anthropic-api-key", version = "latest" } }
  }

  expect_failures = [var.secret_env]
}

run "rejects_public_access" {
  command = plan

  variables {
    invokers = ["allUsers"]
  }

  expect_failures = [var.invokers]
}

run "rejects_unpinned_image" {
  command = plan

  variables {
    image = "us-central1-docker.pkg.dev/example-project/fdekit/fdekit-mcp:latest"
  }

  expect_failures = [var.image]
}
