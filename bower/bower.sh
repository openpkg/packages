#!/bin/sh
NODE_PATH=@l_prefix@/lib/bower
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/bower/bower/bin/bower \
    ${1+"$@"}
