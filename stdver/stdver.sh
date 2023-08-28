#!/bin/sh

exec @l_prefix@/bin/node \
    @l_prefix@/lib/stdver/node_modules/stdver/dst/stdver-cli.js \
    ${1+"$@"}

