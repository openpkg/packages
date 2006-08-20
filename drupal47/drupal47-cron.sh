#!/bin/sh
##
##  drupal47-cron.sh -- Drupal Cron Job
##

server=`grep '^Listen' @l_prefix@/etc/drupal47/drupal47-apache.conf | head -1 | awk '{ print $2; }'`
@l_prefix@/lib/openpkg/curl --silent --compressed http://$server/cron.php || true

