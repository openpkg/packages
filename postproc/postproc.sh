#!/bin/sh

NODE_PATH=@l_prefix@/lib/postproc
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/postproc/postproc/postproc.js \
    ${1+"$@"}

