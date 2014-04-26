#!/bin/sh

if [ -f $HOME/.pm2/custom_options.sh ]; then
    . $HOME/.pm2/custom_options.sh
fi

@l_prefix@/bin/node \
    $PM2_NODE_OPTIONS \
    @l_prefix@/lib/node-pm2/bin/pm2 \
    ${1+"$@"}

