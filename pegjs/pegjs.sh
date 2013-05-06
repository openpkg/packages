#!/bin/sh
@l_prefix@/bin/node \
    @l_prefix@/lib/pegjs/cli.js \
    ${1+"$@"}
