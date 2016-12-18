#!/bin/sh
NODE_PATH=@l_prefix@/lib/code2xml
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/code2xml/code2xml/code2xml.js \
    ${1+"$@"}
