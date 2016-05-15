#!/bin/sh

if [ $# -lt 1 ]; then
    echo "USAGE: cockroach-user <username> <command> [...]" 1>&2
    exit 1
fi
username="$1"
shift
if [ ! -f @l_prefix@/etc/cockroach/cockroach-client-$username.crt ]; then
    echo "ERROR: no certificate/key pair found for user \"$username\"" 1>&2
    exit 1
fi
exec @l_prefix@/bin/cockroach user \
    --ca-cert=@l_prefix@/etc/cockroach/cockroach-ca.crt \
    --cert=@l_prefix@/etc/cockroach/cockroach-client-$username.crt \
    --key=@l_prefix@/etc/cockroach/cockroach-client-$username.key \
    ${1+"$@"}

