#! /bin/sh

# SVR4 virtual network interface manipulation
#/sbin/ifconfig $1:48 >/dev/null 2>&1 || \
#    /usr/sbin/ifconfig $1:48 plumb && \
#    /sbin/ifconfig $1:48 127.0.0.2 broadcast 127.0.0.255 netmask 255.255.255.0 up

# SVR4 IP routing
#/usr/sbin/route add 127.0.0.2 127.0.0.1

# BSD virtual network interface manipulation
#/sbin/ifconfig $1:48 >/dev/null 2>&1 || \
#    /sbin/ifconfig $1:48 alias 127.0.0.2 broadcast 127.0.0.255 netmask 255.255.255.255 up

# BSD IP routing
#/sbin/route add 127.0.0.2 127.0.0.1 $1:48

# Debian Linux virtual network interface manipulation
#/sbin/ifconfig $1:48 >/dev/null 2>&1 || \
#    /sbin/ifconfig $1:48 127.0.0.2 broadcast 127.0.0.255 netmask 255.255.255.0 up

# Other Linux virtual network interface manipulation
#/sbin/ip addr add 127.0.0.2/24 dev $1:48

# Linux IP routing
#/sbin/route add -host 127.0.0.2 dev $1:48
