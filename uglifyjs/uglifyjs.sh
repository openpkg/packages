#!/bin/sh
NODE_PATH=@l_prefix@/lib/uglifyjs
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/uglifyjs/uglify-js/bin/uglifyjs \
    ${1+"$@"}
