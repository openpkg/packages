#!/bin/sh

NODE_PATH=@l_prefix@/lib/nunjucks
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/nunjucks/@rse/nunjucks-cli/nunjucks.js \
    -e @rse/nunjucks-addons \
    ${1+"$@"}

