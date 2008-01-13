#!/bin/sh
##
##  cacti-cron.sh -- Cacti Cron Job
##

@l_prefix@/bin/php \
     -d safe_mode=off \
     @l_prefix@/share/cacti/poller.php \
     >/dev/null 2>&1 || true

