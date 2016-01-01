#!/bin/sh
NODE_PATH=@l_prefix@/lib/jshint
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/jshint/jshint/bin/jshint \
    ${1+"$@"}
