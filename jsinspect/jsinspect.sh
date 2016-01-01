#!/bin/sh
NODE_PATH=@l_prefix@/lib/jsinspect
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/jsinspect/jsinspect/bin/jsinspect \
    ${1+"$@"}
