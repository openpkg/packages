#!/bin/sh
NODE_PATH=@l_prefix@/lib/gulp
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/gulp/gulp/bin/gulp.js \
    ${1+"$@"}
