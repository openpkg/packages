#!/bin/sh
@l_prefix@/bin/rhino \
    @l_prefix@/lib/pegjs/pegjs-main.js \
    @l_prefix@/lib/pegjs \
    ${1+"$@"}
