#!/bin/sh

NODE_PATH=@l_prefix@/lib/assemblyscript
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/assemblyscript/assemblyscript/bin/asinit \
    ${1+"$@"}

