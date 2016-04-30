#!/bin/sh
NODE_PATH=@l_prefix@/lib/mqtt
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/mqtt/mqtt/mqtt.js \
    ${1+"$@"}
