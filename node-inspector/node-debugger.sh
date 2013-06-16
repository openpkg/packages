#!/bin/sh
@l_prefix@/bin/node-inspector &
@l_prefix@/bin/node --debug-brk \
    ${1+"$@"}
