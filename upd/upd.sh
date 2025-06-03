#!/bin/sh

exec @l_prefix@/bin/node \
    @l_prefix@/lib/upd/node_modules/upd/upd.js \
    ${1+"$@"}

