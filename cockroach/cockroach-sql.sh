#!/bin/sh

if [ $# -lt 3 ]; then
    echo "USAGE: cockroach-sql <username> <hostname> <database> [...]" 1>&2
    exit 1
fi

username="$1"; shift
hostname="$1"; shift
database="$1"; shift

if [ ! -f @l_prefix@/etc/cockroach/cockroach-client-$username.crt ]; then
    echo "ERROR: no certificate/key pair found for user \"$username\"" 1>&2
    exit 1
fi

exec @l_prefix@/bin/cockroach sql \
    --user=$username \
    --host=$hostname \
    --database=$database \
    --ca-cert=@l_prefix@/etc/cockroach/cockroach-ca.crt \
    --cert=@l_prefix@/etc/cockroach/cockroach-client-$username.crt \
    --key=@l_prefix@/etc/cockroach/cockroach-client-$username.key \
    ${1+"$@"}

