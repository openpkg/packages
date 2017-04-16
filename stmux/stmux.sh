#!/bin/sh
NODE_PATH=@l_prefix@/lib/stmux
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/stmux/stmux/bin/stmux.js \
    ${1+"$@"}
