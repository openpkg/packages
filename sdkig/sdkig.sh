#!/bin/sh

NODE_PATH=@l_prefix@/lib/sdkig
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/sdkig/sdkig/sdkig.js \
    ${1+"$@"}

