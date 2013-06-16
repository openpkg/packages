#!/bin/sh
exec @l_prefix@/bin/node \
    @l_prefix@/lib/node-inspector/bin/inspector.js \
    ${1+"$@"}
