#!/bin/sh
NODE_PATH=@l_prefix@/lib/yo
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/yo/bin/yo \
    ${1+"$@"}
