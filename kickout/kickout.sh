#!/bin/sh
NODE_PATH=@l_prefix@/lib/kickout
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/kickout/kickout/kickout.js \
    ${1+"$@"}
