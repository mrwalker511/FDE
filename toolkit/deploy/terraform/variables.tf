variable "project_id" {
  description = "Google Cloud project to deploy into."
  type        = string
}

variable "region" {
  description = "Region for the Cloud Run service, for example us-central1."
  type        = string
}

variable "service_name" {
  description = "Cloud Run service name. Also used to name its service account."
  type        = string
  default     = "fdekit-mcp"
}

variable "image" {
  description = "Full container image, tagged by commit, for example REGION-docker.pkg.dev/PROJECT/fdekit/fdekit-mcp:abc1234."
  type        = string

  validation {
    condition     = !endswith(var.image, ":latest") && length(regexall(":[^/]+$|@sha256:", var.image)) > 0
    error_message = "Pin the image to a tag or digest, not :latest or no tag, so you know what is running."
  }
}

variable "port" {
  description = "Port the container listens on."
  type        = number
  default     = 8000
}

variable "secret_env" {
  description = "Environment variables filled from Secret Manager: name => { secret, version }. Pin version to a number."
  type = map(object({
    secret  = string
    version = string
  }))
  default = {}

  validation {
    condition     = alltrue([for s in values(var.secret_env) : can(regex("^[0-9]+$", s.version))])
    error_message = "Pin each secret to a version number. \"latest\" changes under a running service without a deploy."
  }
}

variable "invokers" {
  description = "Who may call the service, for example [\"user:you@example.com\"] or [\"serviceAccount:...\"]."
  type        = list(string)
  default     = []

  validation {
    condition     = !contains(var.invokers, "allUsers") && !contains(var.invokers, "allAuthenticatedUsers")
    error_message = "This module never makes the service public. Name the people or service accounts that call it."
  }
}

variable "ingress" {
  description = "Which network traffic may reach the service. INGRESS_TRAFFIC_INTERNAL_ONLY keeps it off the internet."
  type        = string
  default     = "INGRESS_TRAFFIC_ALL"

  validation {
    condition = contains([
      "INGRESS_TRAFFIC_ALL",
      "INGRESS_TRAFFIC_INTERNAL_ONLY",
      "INGRESS_TRAFFIC_INTERNAL_LOAD_BALANCER",
    ], var.ingress)
    error_message = "Use one of Cloud Run's ingress settings."
  }
}

variable "max_instances" {
  description = "Upper limit on instances, so a traffic spike or a loop can't run up the bill."
  type        = number
  default     = 2
}

variable "deletion_protection" {
  description = "Keep true for a customer's service. Set false for a demo you will destroy."
  type        = bool
  default     = true
}
