#!/bin/sh

exec @l_prefix@/bin/cockroach sql \
    --ca-cert=@l_prefix@/etc/cockroach/ca.crt \
    --cert=@l_prefix@/etc/cockroach/client.crt \
    --key=@l_prefix@/etc/cockroach/client.key \
    ${1+"$@"}

