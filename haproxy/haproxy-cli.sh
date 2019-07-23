#!/bin/sh
if [ $# -eq 0 ]; then
    set -- help
fi
echo "$*" | \
@l_prefix@/bin/socat \
    @l_prefix@/var/haproxy/run/haproxy.sock \
    stdio
