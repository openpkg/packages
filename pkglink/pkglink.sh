#!/bin/sh
NODE_PATH=@l_prefix@/lib/pkglink
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/pkglink/pkglink/bin/pkglink.js \
    ${1+"$@"}
