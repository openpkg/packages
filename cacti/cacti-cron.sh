#!/bin/sh
##
##  cacti-cron.sh -- Cacti Cron Job
##

server=`grep '^Listen' @l_prefix@/etc/cacti/cacti-apache.conf | head -1 | awk '{ print $2; }'`
@l_prefix@/bin/wget -0 - \
    http://$server/cacti/cmd.php \
    >/dev/null 2>&1 || true

