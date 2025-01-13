#!/bin/sh

NODE_PATH=@l_prefix@/lib/vlt
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/vlt/vlt/vlt.js \
    ${1+"$@"}

