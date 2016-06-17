#!/bin/sh
NODE_PATH=@l_prefix@/lib/envset
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/envset/envset/bin/envset \
    ${1+"$@"}
