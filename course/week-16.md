# Week 16: Cloud and infrastructure as code

*[Course home](README.md) · Unit 5: Depth · Mon, Apr 12 to Sun, Apr 18 · Previous: [Week 15](week-15.md) · Next: [Week 17](week-17.md)*

**Goal:** the week 11 deploy rewritten as Terraform, tested offline, running as its own least-privilege identity, with pinned secrets and only named callers. One cloud, Google Cloud, in depth.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-a-deploy-someone-else-can-review) below.  
  **Done when:** you can say what Terraform state holds, why the service needs its own service account, and what ingress controls that IAM doesn't.

- [ ] **2. Install Terraform and run the toolkit's module tests** (short)  
  Install Terraform 1.7 or newer from [HashiCorp's install page](https://developer.hashicorp.com/terraform/install). Then run the [toolkit's Cloud Run module](../toolkit/deploy/terraform/README.md) tests, which need no cloud account:

  ```bash
  cd ~/code/FDE/toolkit/deploy/terraform
  terraform init -backend=false
  terraform test
  ```

  **Done when:** all six tests pass, and you can say what each of the three "rejects" tests protects against.

### Part 2: build

- [ ] **3. Write the patient summaries deploy as Terraform** (long)  
  In `~/code/patient_summaries/deploy/terraform/`, write the week 11 deploy as Terraform, using the toolkit module as your worked example: its own service account, read access to only the secrets it uses, the Anthropic key mounted at a pinned version, a ceiling on instances, and invokers you name. Week 11 also used managed Postgres; add it here or keep it outside Terraform for now, and say which in the README.  
  **Done when:** `terraform validate` passes and the plan creates nothing with a broad role such as `roles/editor`.

- [ ] **4. Test it offline** (medium)  
  Copy the toolkit's `tests/plan.tftest.hcl` pattern: a mock provider, runs that check what the plan builds, and runs that `expect_failures` on bad input. Add one test of your own that fails if anyone grants the runtime service account a project-wide role.  
  **Done when:** `terraform test` passes, and breaking each rule on purpose makes its test fail.

### Part 3: the main build

- [ ] **5. Apply it, call it, and tear it down** (long)  
  Only on a Google Cloud project you own. Create a bucket for state with object versioning on, add a `gcs` backend block that points to it (HashiCorp's [gcs backend](https://developer.hashicorp.com/terraform/language/backend/gcs) page highly recommends versioning, and the backend locks state while it runs), and run `terraform plan`. Read the plan before you apply it. Then call the service twice:

  ```bash
  curl -s -o /dev/null -w "%{http_code}\n" "$URL"     # no identity: expect 403
  curl -H "Authorization: Bearer $(gcloud auth print-identity-token)" "$URL"
  ```

  The second call works only for a caller with `roles/run.invoker`, as Google's [developer authentication page](https://docs.cloud.google.com/run/docs/authenticating/developers) describes. When you're done, `terraform destroy` with the same variables.  
  **Done when:** the first call is refused, the second gets your app's normal response, the README has the monthly cost estimate at a stated volume, and nothing is left running.

### TypeScript track

- [ ] **6. Deploy the review screen with the same module** (short)  
  The module only cares about the image. Point it at the review screen's image from week 11, with `service_name = "summaries-review"`, and run `terraform plan`.  
  **Done when:** the plan shows a second service with its own service account, and you can say why the two shouldn't share one.

### Practice engagement

- [ ] **7. Ask Priya how infrastructure changes are made** (short)  
  Role-play [Priya Raman](../discovery/mock-customer/personas.md) and ask how a change to the cloud tenant gets made and reviewed, and what went wrong with the 2025 portal bot.  
  **Done when:** your field note says how changes are made there, and one risk that your Terraform from this week removes.

### Wrap-up

- [ ] **8. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 15](week-15.md#self-check) and [week 13](week-13.md#self-check) without looking.

### Optional: interview rep

- [ ] **9.** Redo [design drill 4: Claude in the customer's tenant](../interview-prep/system-design/04-deploy-in-customer-tenant.md) cold, and draw the IAM for it: which identity calls what, with which role.

## Lesson: a deploy someone else can review

*Background for the steps above. Read it in step 1.*

### Why write infrastructure as code

The week 11 deploy was a script that ran commands. It worked, but a customer's platform team can't review a change before it happens, and nobody can see what's running without opening the console. Terraform describes what should exist, shows a plan of what it will change, and only then changes it. The plan is the review: read it every time.

### State, and what to keep out of it

Terraform keeps a state file that maps your code to the real resources. HashiCorp's docs warn that state can contain sensitive values, and recommend a remote backend for anything shared ([Terraform state](https://developer.hashicorp.com/terraform/language/state)). Two habits follow. Store state in a remote backend with versioning and locking, such as a Cloud Storage bucket for the `gcs` backend. And keep secret values out of Terraform entirely: let it say *which* secret and version to mount, and put the value in Secret Manager yourself.

### Least privilege on Google Cloud

**A service account per service.** If you don't give a Cloud Run service an identity, it runs as the Compute Engine default service account, which Google warns may have the Editor role on the whole project. Google recommends a user-managed service account with only the permissions the service needs ([service identity](https://docs.cloud.google.com/run/docs/securing/service-identity)).

**Access to each secret, not to all of them.** Cloud Run needs `roles/secretmanager.secretAccessor` to read a secret. Grant it on each secret the service uses, not on the project. Google's page also recommends pinning environment-variable secrets to a version rather than `latest` ([Cloud Run secrets](https://docs.cloud.google.com/run/docs/configuring/services/secrets)).

**Named callers only.** `roles/run.invoker` decides who may call the service. Granting it to `allUsers` makes the service public. The toolkit module refuses that, and so should yours.

### Networking: ingress is a second layer

Cloud Run's ingress setting decides which network traffic can reach the service at all: **All** accepts traffic from the internet, **Internal** admits only internal sources such as the same project's VPC networks, and **Internal and Cloud Load Balancing** adds external load balancers but blocks direct requests to the `run.app` address. Google describes ingress and IAM as layered: ingress is checked first, at the network edge, and IAM still applies to whatever gets through ([ingress](https://docs.cloud.google.com/run/docs/securing/ingress)). For a pilot, IAM with named invokers is enough; for a customer's production, ask which ingress their security team requires.

### Testing without a cloud account

`terraform test` runs `.tftest.hcl` files. A `mock_provider` block stands in for the real provider, so tests need no credentials and create nothing; it needs Terraform 1.7 or newer ([mocks](https://developer.hashicorp.com/terraform/language/tests/mocking)). Use it for the rules you never want broken: the service's identity, its roles, and what it refuses.

### Worked example: the toolkit module, rule by rule

The [toolkit module](../toolkit/deploy/terraform/README.md) turns each rule above into code you can point to:

| Rule | Where it is | What enforces it |
|---|---|---|
| Its own identity | `google_service_account.runtime`, set as `template.service_account` | Test `runs_as_its_own_service_account` |
| Read one secret, nothing more | `google_secret_manager_secret_iam_member` with `for_each` over the secrets used | Test `secret_access_is_per_secret_and_read_only` |
| Pinned secret versions | A validation on `var.secret_env` that only accepts version numbers | Test `rejects_latest_secret` |
| Pinned images | A validation on `var.image` that refuses `:latest` and untagged images | Test `rejects_unpinned_image` |
| Never public | A validation on `var.invokers` that refuses `allUsers` | Test `rejects_public_access` |
| A cost ceiling | `scaling.max_instance_count`, 2 by default | Test `only_named_invokers` checks it too |

Notice where each rule lives. A rule in a variable validation fails at `plan`, before anything changes, with a message that says why. A rule only in a review comment fails the day someone is in a hurry.

## Self-check

1. A teammate wants to put the Anthropic API key in a Terraform variable so the whole deploy is in one place. What do you say?

    <details><summary>Answer</summary>

    Keep the value out of Terraform, because state can hold sensitive values and is stored and shared. Put the key in Secret Manager, and have Terraform reference the secret and a pinned version only.

    </details>

2. Why does a Cloud Run service need its own service account?

    <details><summary>Answer</summary>

    Without one it runs as the Compute Engine default service account, which can have the Editor role on the whole project. A compromised service would then have that much access. Its own account can hold only what it needs.

    </details>

3. Why pin a secret to version 3 instead of `latest`?

    <details><summary>Answer</summary>

    You know exactly which value is running, a rotation is a deliberate deploy that you can roll back, and new instances don't silently pick up a different value from old ones.

    </details>

4. The service has ingress set to All and no `allUsers` invoker. Is it public?

    <details><summary>Answer</summary>

    It's reachable from the internet, but requests without an identity token from a caller with `roles/run.invoker` are refused. Ingress and IAM are separate layers; a stricter ingress setting would also block the traffic before IAM is checked.

    </details>

5. What can `terraform test` with a mock provider prove, and what can't it?

    <details><summary>Answer</summary>

    It proves what your configuration asks for: identities, roles, validations and refusals, with no account and no cost. It can't prove the cloud accepts it or that the service works once deployed. That's what the real plan, apply and the two `curl` calls are for.

    </details>

Next: [Week 17: auth, security and audit](week-17.md)
