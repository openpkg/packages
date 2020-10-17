#!/bin/sh

NODE_PATH=@l_prefix@/lib/cvma
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/cvma/cvma/cvma-cli.js \
    ${1+"$@"}

