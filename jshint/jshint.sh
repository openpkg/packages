#!/bin/sh
NODE_PATH=@l_prefix@/lib/jshint/src:@l_prefix@/lib/jshint/node_modules
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/jshint/bin/jshint \
    ${1+"$@"}
