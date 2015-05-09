#!/bin/sh
NODE_PATH=@l_prefix@/lib/svg2ttf
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/svg2ttf/svg2ttf.js \
    ${1+"$@"}
