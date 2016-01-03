#!/bin/sh
NODE_PATH=@l_prefix@/lib/browsersync
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/browsersync/browser-sync/bin/browser-sync.js \
    ${1+"$@"}
