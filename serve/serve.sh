#!/bin/sh
NODE_PATH=@l_prefix@/lib/serve
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/serve/serve/bin/serve.js \
    ${1+"$@"}
