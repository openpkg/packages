#!/bin/sh
##
##  kde.sh -- OpenPKG startup script for K Desktop Environment
##

PATH="@l_prefix@/libexec/kde:$PATH"
export PATH

if [ $# -gt 0 ]; then
    exec "$@"
else
    exec startkde
fi

