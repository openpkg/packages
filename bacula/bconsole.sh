#!/bin/sh
if [ $# = 1 ]; then
   case "$1" in
       -* ) ;;
        * ) set -- -c $1.conf ;;
   esac
fi
#   The following works, because bconsole accepts multiple '-c' options.
#   The last '-c' wins.
exec @l_prefix@/sbin/bconsole -c @l_prefix@/etc/bacula/bconsole.conf "$@"
