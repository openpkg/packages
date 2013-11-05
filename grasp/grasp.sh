#!/bin/sh
exec @l_prefix@/bin/node \
    @l_prefix@/lib/grasp/bin/grasp \
    ${1+"$@"}
