#!/bin/sh

@l_prefix@/sbin/consul-acl-update \
    -i "`(cat client.token) 2>/dev/null`" \
    -n "Client Token" \
    -t "client" \
    client.hcl | tee client.token.new
mv client.token.new client.token

