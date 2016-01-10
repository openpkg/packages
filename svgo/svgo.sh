#!/bin/sh
NODE_PATH=@l_prefix@/lib/svgo
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/svgo/svgo/bin/svgo \
    ${1+"$@"}
