#!/bin/sh

cd @l_prefix@/var/cfssl/dat || exit $?
@l_prefix@/bin/cfssl genkey -initca @l_prefix@/etc/cfssl/ca.json | \
    @l_prefix@/bin/cfssl-json -bare ca

