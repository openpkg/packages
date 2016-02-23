#!/bin/sh
NODE_PATH=@l_prefix@/lib/watch
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/watch/watch/cli.js \
    ${1+"$@"}
