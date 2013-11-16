#!/bin/sh
NODE_PATH=@l_prefix@/lib/eslint
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/jsonlint/lib/cli.js \
    ${1+"$@"}
