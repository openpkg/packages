#!/bin/sh

# Solaris virtual network interface manipulation
#/sbin/ifconfig $1:48 >/dev/null 2>&1 || \
#    /usr/sbin/ifconfig $1:48 plumb && \
#    /sbin/ifconfig $1:48 127.0.0.2 netmask 255.255.255.0 up

# Solaris IP routing
#/usr/sbin/route add 127.0.0.2 127.0.0.1

# BSD virtual network interface manipulation
#/sbin/ifconfig $1 >/dev/null 2>&1 || \
#    /sbin/ifconfig $1 alias 127.0.0.2 netmask 255.255.255.255

# BSD IP routing
#/sbin/route add 127.0.0.2 127.0.0.1 $1

# Linux virtual network interface manipulation
#/sbin/ip addr add 127.0.0.2/24 dev $1

# Linux IP routing
#/sbin/route add 127.0.0.2 127.0.0.1 $1
