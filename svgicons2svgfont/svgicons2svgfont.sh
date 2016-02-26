#!/bin/sh
NODE_PATH=@l_prefix@/lib/svgicons2svgfont
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/svgicons2svgfont/svgicons2svgfont/bin/svgicons2svgfont.js \
    ${1+"$@"}
