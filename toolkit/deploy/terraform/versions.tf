terraform {
  # 1.7 is the first version with mock providers, which the tests use.
  required_version = ">= 1.7.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = ">= 6.0"
    }
  }
}
