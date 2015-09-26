#!/bin/sh
NODE_PATH=@l_prefix@/lib/wscat
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/wscat/bin/wscat \
    ${1+"$@"}
