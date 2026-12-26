# Cloud Run service for the toolkit's MCP server, with its own least-privilege identity.
# Same deployment as ../deploy-cloud-run.sh, written as code you can review and test.

# A service account for this service only. Without one, Cloud Run uses the Compute
# Engine default service account, which can have broad project roles.
resource "google_service_account" "runtime" {
  project      = var.project_id
  account_id   = substr("${var.service_name}-run", 0, 30)
  display_name = "Runtime identity for ${var.service_name}"
}

# Read access to each secret the service uses, granted on that secret and nothing else.
resource "google_secret_manager_secret_iam_member" "runtime_reads" {
  for_each = { for s in distinct([for v in values(var.secret_env) : v.secret]) : s => s }

  project   = var.project_id
  secret_id = each.value
  role      = "roles/secretmanager.secretAccessor"
  member    = google_service_account.runtime.member
}

resource "google_cloud_run_v2_service" "mcp" {
  project             = var.project_id
  name                = var.service_name
  location            = var.region
  ingress             = var.ingress
  deletion_protection = var.deletion_protection

  template {
    service_account = google_service_account.runtime.email

    scaling {
      max_instance_count = var.max_instances
    }

    containers {
      image = var.image

      ports {
        container_port = var.port
      }

      dynamic "env" {
        for_each = var.secret_env
        content {
          name = env.key
          value_source {
            secret_key_ref {
              secret  = env.value.secret
              version = env.value.version
            }
          }
        }
      }
    }
  }

  # The secret has to be readable before the first revision starts.
  depends_on = [google_secret_manager_secret_iam_member.runtime_reads]
}

# Only the named callers may invoke the service. Nothing here grants allUsers.
resource "google_cloud_run_v2_service_iam_member" "invokers" {
  for_each = toset(var.invokers)

  project  = var.project_id
  location = var.region
  name     = google_cloud_run_v2_service.mcp.name
  role     = "roles/run.invoker"
  member   = each.value
}
