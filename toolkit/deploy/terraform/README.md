# Cloud Run with Terraform

The same deployment as [`../deploy-cloud-run.sh`](../deploy-cloud-run.sh), written as Terraform so a customer's platform team can review it, and tested offline so you can change it with confidence. Built in [week 16](../../../course/week-16.md).

It creates four things:

- **A service account for this service only.** Without one, Cloud Run runs as the Compute Engine default service account, which Google warns can have the Editor role on the whole project. Google recommends a user-managed service account with the fewest permissions the service needs ([service identity](https://docs.cloud.google.com/run/docs/securing/service-identity)).
- **Read access to each secret it uses,** granted on that secret alone with `roles/secretmanager.secretAccessor`, which is the role Cloud Run needs to read a secret ([Cloud Run secrets](https://docs.cloud.google.com/run/docs/configuring/services/secrets)).
- **The Cloud Run service,** with secrets mounted as environment variables at a pinned version, an image pinned to a tag or digest, and a ceiling on instances. Google's secrets page recommends pinning a version for environment-variable secrets instead of using `latest`.
- **Invoker grants for the people or service accounts you name.** The module refuses `allUsers` and `allAuthenticatedUsers`, so it can't make the service public by accident.

Secret values never pass through Terraform. It only stores which secret and version to mount, which matters because Terraform state can contain sensitive values and should live in a remote backend for any shared project ([Terraform state](https://developer.hashicorp.com/terraform/language/state)).

## Test it offline

You need Terraform 1.7 or newer. The tests replace Google Cloud with a mock provider, so they need no account, credentials or network after `init` downloads the provider ([mocks](https://developer.hashicorp.com/terraform/language/tests/mocking)).

```bash
cd toolkit/deploy/terraform
terraform init -backend=false
terraform fmt -check -recursive
terraform validate
terraform test
```

Six tests run: three check what a good plan builds, and three check that the module refuses a `latest` secret, a public invoker and an unpinned image.

## Deploy it

Only on a project you're allowed to use, after the image is pushed (the shell script's first steps do that):

```bash
terraform init            # add a backend block for a shared project first
terraform plan \
  -var project_id=YOUR_PROJECT -var region=us-central1 \
  -var image=us-central1-docker.pkg.dev/YOUR_PROJECT/fdekit/fdekit-mcp:abc1234 \
  -var 'secret_env={ANTHROPIC_API_KEY={secret="anthropic-api-key",version="1"}}' \
  -var 'invokers=["user:you@example.com"]' \
  -var deletion_protection=false
```

Read the plan before you apply it. For a demo, run `terraform destroy` with the same variables when it's over.
