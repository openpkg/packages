#!/bin/sh
exec @l_prefix@/bin/php \
    @l_prefix@/libexec/matomo/console \
    ${1+"$@"}
