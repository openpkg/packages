#!/bin/sh
NODE_PATH=@l_prefix@/lib/traceur
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/traceur/traceur/src/node/command.js \
    ${1+"$@"}
