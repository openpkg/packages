#!/bin/sh
NODE_PATH=@l_prefix@/lib/glyphs2font
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/glyphs2font/glyphs2font/glyphs2font.js \
    ${1+"$@"}
