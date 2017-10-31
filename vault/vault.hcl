##
##  vault.hcl -- Vault Server Configuration
##

disable_mlock     = true

listener "tcp" {
    address       = "127.0.0.1:8200"
    tls_disable   = 0
    tls_cert_file = "@l_prefix@/etc/vault/vault-tls-sv.crt"
    tls_key_file  = "@l_prefix@/etc/vault/vault-tls-sv.key"
}

storage "file" {
    path          = "@l_prefix@/var/vault/db"
}

# storage "consul" {
#     address       = "127.0.0.1:8500"
#     path          = "vault"
#     scheme        = "http"
# }

