#!/bin/sh
NODE_PATH=@l_prefix@/lib/hostid
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/hostid/hostid/hostid-cli.js \
    ${1+"$@"}
