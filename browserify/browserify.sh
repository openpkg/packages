#!/bin/sh
NODE_PATH=@l_prefix@/lib/browserify
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/browserify/browserify/bin/cmd.js \
    ${1+"$@"}
