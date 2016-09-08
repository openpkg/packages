#!/bin/sh
NODE_PATH=@l_prefix@/lib/webpack
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/webpack/webpack/bin/webpack.js \
    ${1+"$@"}
