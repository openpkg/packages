#!/bin/sh
NODE_PATH=@l_prefix@/lib/es6-transpiler
export NODE_PATH
exec @l_prefix@/bin/node --harmony \
    @l_prefix@/lib/es6-transpiler/es6toes5.js \
    ${1+"$@"}
