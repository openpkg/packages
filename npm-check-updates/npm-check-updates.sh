#!/bin/sh
NODE_PATH=@l_prefix@/lib/npm-check-updates
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/npm-check-updates/npm-check-updates/bin/npm-check-updates \
    ${1+"$@"}
