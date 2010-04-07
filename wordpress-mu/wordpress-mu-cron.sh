#!/bin/sh
##
##  wordpress-mu-cron.sh -- WordPress Cron Job Trigger
##

server=`grep '^Listen' @l_prefix@/etc/wordpress-mu/wordpress-mu-apache.conf | head -1 | awk '{ print $2; }'`
@l_prefix@/bin/wget -qO /dev/null http://$server/wp-mail.php >/dev/null 2>&1 || true

