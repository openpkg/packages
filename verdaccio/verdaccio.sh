#!/bin/sh
NODE_PATH="@l_prefix@/lib/verdaccio"
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/verdaccio/build/lib/cli.js \
    ${1+"$@"}
