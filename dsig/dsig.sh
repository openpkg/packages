#!/bin/sh

NODE_PATH=@l_prefix@/lib/dsig
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/dsig/dsig/src/dsig-cli.js \
    ${1+"$@"}

