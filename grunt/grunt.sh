#!/bin/sh
NODE_PATH=@l_prefix@/lib/grunt
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/grunt/grunt-cli/bin/grunt \
    ${1+"$@"}
