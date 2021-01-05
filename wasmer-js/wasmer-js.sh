#!/bin/sh

NODE_PATH=@l_prefix@/lib/wasmer-js
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/wasmer-js/@wasmer/cli/lib/index.js \
    ${1+"$@"}

