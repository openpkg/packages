#!/bin/sh

exec @l_prefix@/bin/node \
    @l_prefix@/lib/kickout/node_modules/kickout/kickout.js \
    ${1+"$@"}

