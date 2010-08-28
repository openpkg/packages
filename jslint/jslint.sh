#!/bin/sh
@l_prefix@/bin/rhino \
    @l_prefix@/lib/jslint/jslint.js \
    ${1+"$@"}
