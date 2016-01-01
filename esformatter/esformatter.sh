#!/bin/sh
NODE_PATH=@l_prefix@/lib/esformatter
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/esformatter/esformatter/bin/esformatter \
    ${1+"$@"}
