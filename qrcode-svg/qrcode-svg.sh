#!/bin/sh

NODE_PATH=@l_prefix@/lib/qrcode-svg
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/qrcode-svg/qrcode-svg/bin/qrcode-svg.js \
    ${1+"$@"}

