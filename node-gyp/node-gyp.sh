#!/bin/sh
NODE_PATH=@l_prefix@/lib/node-gyp
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/node-gyp/node-gyp/bin/node-gyp.js \
    ${1+"$@"}
