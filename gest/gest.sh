#!/bin/sh
NODE_PATH=@l_prefix@/lib/gest
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/gest/graphicli/bin/gest.js \
    ${1+"$@"}
