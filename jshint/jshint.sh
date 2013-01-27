#!/bin/sh
exec @l_prefix@/bin/node \
    @l_prefix@/lib/jshint/jshint.js \
    ${1+"$@"}
