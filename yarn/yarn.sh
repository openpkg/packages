#!/bin/sh
NODE_PATH=@l_prefix@/lib/yarn
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/yarn/yarnpkg/bin/yarn.js \
    ${1+"$@"}
