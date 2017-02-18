#!/bin/sh
NODE_PATH=@l_prefix@/lib/njx
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/njx/njx/cli.js \
    ${1+"$@"}
