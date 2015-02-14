#!/bin/sh
NODE_PATH="@l_prefix@/lib/statsd"
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/statsd/statsd/stats.js \
    ${1+"$@"}
