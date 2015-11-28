#!/bin/sh
NODE_PATH=@l_prefix@/lib/tslint
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/tslint/tslint/bin/tslint \
    ${1+"$@"}
