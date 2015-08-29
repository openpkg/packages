#!/bin/sh
NODE_PATH=@l_prefix@/lib/svg-font-dump
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/svg-font-dump/svg-font-dump.js \
    ${1+"$@"}
