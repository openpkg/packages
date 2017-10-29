#!/bin/sh

if [ $# -lt 3 ]; then
    echo "USAGE: cockroach-init <hostname>" 1>&2
    exit 1
fi

hostname="$1"; shift

exec @l_prefix@/bin/cockroach init \
    --host=$hostname \
    --certs-dir=@l_prefix@/etc/cockroach \
    ${1+"$@"}

