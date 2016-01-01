#!/bin/sh
NODE_PATH=@l_prefix@/lib/inline-assets
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/inline-assets/inline-assets/bin/inline-assets.js \
    ${1+"$@"}
