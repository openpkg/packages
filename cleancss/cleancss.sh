#!/bin/sh
NODE_PATH=@l_prefix@/lib/cleancss
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/cleancss/clean-css/bin/cleancss \
    ${1+"$@"}
