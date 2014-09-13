#!/bin/sh
NODE_PATH=@l_prefix@/lib/lodash
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/lodash/bin/lodash \
    ${1+"$@"}
