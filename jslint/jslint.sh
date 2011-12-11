#!/bin/sh
exec @l_prefix@/bin/node \
    @l_prefix@/lib/jslint/jslint.js \
    ${1+"$@"}
