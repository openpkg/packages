#!/bin/sh

#Solaris virtual network interface manipulation
#/sbin/ifconfig $1:48 >/dev/null 2>&1 && \
#    /usr/sbin/ifconfig $1:48 down && \
#    /sbin/ifconfig $1:48 unplumb

# Solaris IP routing
#/usr/sbin/route delete 127.0.0.2 127.0.0.1

# BSD virtual network interface manipulation
#/sbin/ifconfig $1 >/dev/null 2>&1 && \
#    /sbin/ifconfig $1 -alias 127.0.0.2

# BSD IP routing
#/sbin/route delete 127.0.0.2 127.0.0.1 $1

# Linux virtual network interface manipulation
#/sbin/ip addr del 127.0.0.2/24 dev $1

# Linux IP routing
#/sbin/route delete 127.0.0.2 127.0.0.1 $1
