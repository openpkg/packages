#!/bin/sh
NODE_PATH=@l_prefix@/lib/eslint
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/eslint/eslint/bin/eslint.js \
    --config @l_prefix@/etc/eslint/eslint.yaml \
    ${1+"$@"}
