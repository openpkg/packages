#!/bin/sh
##
##  acmetool-hook.sh -- ACMETool hook for live-updates
##

EVENT_NAME="$1"
shift

if [ ".$EVENT_NAME" = ".live-updated" ]; then
    #   reload Apache, if present
    if [ -x @l_prefix@/sbin/apache ]; then
        @l_prefix@/bin/sudo @l_prefix@/bin/openpkg rc apache reload
    fi

    #   reload NGINX, if present
    if [ -x @l_prefix@/sbin/nginx ]; then
        @l_prefix@/bin/sudo @l_prefix@/bin/openpkg rc nginx reload
    fi
fi

