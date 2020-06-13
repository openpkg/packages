#!/bin/sh

NODE_PATH=@l_prefix@/lib/autorespond
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/autorespond/autorespond/autorespond.js \
    ${1+"$@"}

