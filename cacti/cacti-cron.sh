#!/bin/sh
##
##  cacti-cron.sh -- Cacti Cron Job
##

server=`grep '^Listen' @l_prefix@/etc/cacti/cacti-apache.conf | head -1 | awk '{ print $2; }'`
@l_prefix@/bin/wget -qO /dev/null http://$server/cacti/poller.php || true

