#!/bin/sh

exec @l_prefix@/bin/node \
    @l_prefix@/lib/zx/zx/zx.mjs \
    ${1+"$@"}

