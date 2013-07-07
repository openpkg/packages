#!/bin/sh
exec @l_prefix@/lib/node-pm2/bin/pm2 ${1+"$@"}
