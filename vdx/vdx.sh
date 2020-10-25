#!/bin/sh

PATH=@l_prefix@/bin:$PATH
export PATH

NODE_PATH=@l_prefix@/lib/vdx
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/vdx/vdx/src/cli/index.js \
    ${1+"$@"}

