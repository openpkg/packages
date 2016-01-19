#!/bin/sh
NODE_PATH=@l_prefix@/lib/http-server
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/http-server/http-server/bin/http-server \
    ${1+"$@"}
