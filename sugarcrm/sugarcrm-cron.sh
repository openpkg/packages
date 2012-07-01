#!/bin/sh
##
##  sugarcrm-cron -- SugarCRM periodical task execution
##

cd @l_prefix@/libexec/sugarcrm || exit $?
@l_prefix@/bin/php -f cron.php >/dev/null 2>&1 || true

