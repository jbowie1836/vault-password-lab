# Exact match: the app cannot list, modify or delete other secrets.
path "secret/data/vault-password-lab/app" {
  capabilities = ["read"]
}
