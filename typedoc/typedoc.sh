#!/bin/sh
NODE_PATH=@l_prefix@/lib/typedoc
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/typedoc/typedoc/bin/typedoc \
    ${1+"$@"}
