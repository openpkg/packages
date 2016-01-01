#!/bin/sh
exec @l_prefix@/bin/node \
    @l_prefix@/lib/node-inspector/node-inspector/bin/inspector.js \
    ${1+"$@"}
