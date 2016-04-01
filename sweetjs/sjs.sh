#!/bin/sh
NODE_PATH=@l_prefix@/lib/sweetjs
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/sweetjs/sweet.js/bin/sjs \
    ${1+"$@"}
