#!/bin/sh
NODE_PATH=@l_prefix@/lib/nodemon
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/nodemon/nodemon/bin/nodemon.js \
    ${1+"$@"}
