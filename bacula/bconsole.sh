#!/bin/sh
if [ $# = 1 ] ; then
   case "$1" in
       -*) ;;
        *) echo "doing bconsole $1.conf"
           @l_prefix@/sbin/bconsole -c $1.conf
           exit;;
   esac
fi

# The following works, because bconsole accepts multiple '-c' options.
# The last '-c' wins.
exec @l_prefix@/sbin/bconsole -c @l_prefix@/etc/bacula/bconsole.conf "$@"
