#!/bin/sh

exec @l_prefix@/bin/node \
    @l_prefix@/lib/nunjucks/node_modules/@rse/nunjucks-cli/nunjucks.js \
    -e @rse/nunjucks-addons \
    ${1+"$@"}

