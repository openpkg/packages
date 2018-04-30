#!/bin/sh

NODE_PATH=@l_prefix@/lib/artillery
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/artillery/artillery/bin/artillery \
    ${1+"$@"}

