#!/bin/sh
NODE_PATH="@l_prefix@/lib/sinopia"
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/sinopia/lib/cli.js \
    ${1+"$@"}
