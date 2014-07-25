#!/bin/sh
NODE_PATH=@l_prefix@/lib/jscs
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/jscs/bin/jscs \
    ${1+"$@"}
