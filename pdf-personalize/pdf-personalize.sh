#!/bin/sh
NODE_PATH=@l_prefix@/lib/pdf-personalize
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/pdf-personalize/pdf-personalize/pdf-personalize.js \
    ${1+"$@"}
