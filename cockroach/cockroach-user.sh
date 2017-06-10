#!/bin/sh

if [ $# -lt 1 ]; then
    echo "USAGE: cockroach-user <username> <hostname> <command> [...]" 1>&2
    exit 1
fi
username="$1"
shift
if [ ! -f @l_prefix@/etc/cockroach/client.$username.crt ]; then
    echo "ERROR: no certificate/key pair found for user \"$username\"" 1>&2
    exit 1
fi
command="$1"
shift
exec @l_prefix@/bin/cockroach user \
    $command \
    --user=$username \
    --host=$hostname \
    --certs-dir=@l_prefix@/etc/cockroach \
    ${1+"$@"}

