output "url" {
  description = "The service URL. Callers need an identity token for one of the invokers."
  value       = google_cloud_run_v2_service.mcp.uri
}

output "service_account_email" {
  description = "The identity the service runs as."
  value       = google_service_account.runtime.email
}
