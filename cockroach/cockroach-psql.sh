#!/bin/sh

if [ $# -lt 3 ]; then
    echo "USAGE: cockroach-psql <username> <hostname> <database> [...]" 1>&2
    exit 1
fi

username="$1"; shift
hostname="$1"; shift
database="$1"; shift

if [ ! -f @l_prefix@/etc/cockroach/client.$username.crt -o ! -f @l_prefix@/etc/cockroach/client.$username.key ]; then
    echo "ERROR: no certificate/key pair found for user \"$username\"" 1>&2
    exit 1
fi

if [ ! -x @l_prefix@/bin/psql ]; then
    echo "ERROR: no psql(1) command available -- please install OpenPKG package \"postgresql\" first" 1>&2
    exit 1
fi

exec @l_prefix@/bin/psql \
    "user=$username host=$hostname port=26257 dbname=$database sslmode=require \
    sslcert=@l_prefix@/etc/cockroach/client.$username.crt \
    sslkey=@l_prefix@/etc/cockroach/client.$username.key" \
    ${1+"$@"}

