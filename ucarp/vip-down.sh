#! /bin/sh

# From UCARP online documentation
# ---------------------------------------------------------
# Of course, anything can go in this scripts. For instance,
# you may want to add routes, to add something to log files
# or to send mail. And last but not least, you can use a
# script that will connect to your switches and flush their
# ARP cache. The interface name is passed as an argument to
# the called scripts, so feel free to replace "eth0" with
# "$1" in this example.

if [ -x /sbin/route ]; then
    /sbin route delete 127.0.0.2 127.0.0.1 eth0
elif [ -x /usr/sbin/route ]; then
    /usr/sbin route delete 127.0.0.2 127.0.0.1 eth0
fi

