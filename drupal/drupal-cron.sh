#!/bin/sh
##
##  drupal-cron.sh -- Drupal Cron Job
##

server=`grep '^Listen' @l_prefix@/etc/drupal/drupal-apache.conf | head -1 | awk '{ print $2; }'`
@l_prefix@/lib/openpkg/curl --silent --compressed http://$server/cron.php || true

