##
##  vault.hcl -- Vault Server Configuration
##

listener "tcp" {
    address       = "127.0.0.1:8200"
    tls_disable   = 0
    tls_cert_file = "@l_prefix@/etc/vault/vault-tls-sv.crt"
    tls_key_file  = "@l_prefix@/etc/vault/vault-tls-sv.key"
}

backend "file" {
    path          = "@l_prefix@/var/vault/db"
}

# backend "consul" {
#     address       = "127.0.0.1:8500"
#     path          = "vault"
#     scheme        = "http"
# }

