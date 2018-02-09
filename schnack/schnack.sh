#!/bin/sh
NODE_PATH=@l_prefix@/lib/schnack
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/schnack/index.js \
    ${1+"$@"}
