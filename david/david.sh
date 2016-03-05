#!/bin/sh
NODE_PATH=@l_prefix@/lib/david
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/david/david/bin/david.js \
    ${1+"$@"}
