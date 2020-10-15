#!/bin/sh

NODE_PATH=@l_prefix@/lib/bwip-js
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/bwip-js/bwip-js/bin/bwip-js.js \
    ${1+"$@"}

