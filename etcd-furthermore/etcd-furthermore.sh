#!/bin/sh
NODE_PATH=@l_prefix@/lib/etcd-furthermore
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/etcd-furthermore/furthermore/index.js \
    ${1+"$@"}
