#!/bin/sh

#   pass-through execution
exec @l_prefix@/libexec/mattermost/mattermost \
    -c @l_prefix@/etc/mattermost/mattermost.json \
    ${1+"$@"}

