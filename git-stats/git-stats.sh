#!/bin/sh
NODE_PATH=@l_prefix@/lib/git-stats
export NODE_PATH
exec @l_prefix@/bin/node \
    @l_prefix@/lib/git-stats/git-stats/bin/git-stats \
    ${1+"$@"}
