#!/bin/sh
NODE_PATH=@l_prefix@/lib/ttf2svg
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/ttf2svg/ttf2svg/bin/ttf2svg\
    ${1+"$@"}
