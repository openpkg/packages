#! /bin/sh

# SVR4 virtual network interface manipulation
#/sbin/ifconfig $1:48 >/dev/null 2>&1 && \
#    /usr/sbin/ifconfig $1:48 down && \
#    /sbin/ifconfig $1:48 unplumb

# SVR4 IP routing
#/usr/sbin/route delete 127.0.0.2 127.0.0.1

# BSD virtual network interface manipulation
#/sbin/ifconfig $1:48 >/dev/null 2>&1 && \
#    /sbin/ifconfig $1:48 -alias 127.0.0.2 down

# BSD IP routing
#/sbin/route delete 127.0.0.2 127.0.0.1 $1:48

# Debian Linux virtual network interface manipulation
#/sbin/ifconfig $1:48 >/dev/null 2>&1 && \
#    /sbin/ifconfig $1:48 down

# Other Linux virtual network interface manipulation
#/sbin/ip addr del 127.0.0.2/24 dev $1:48

# Linux IP routing
#/sbin/route delete -host 127.0.0.2 $1:48
