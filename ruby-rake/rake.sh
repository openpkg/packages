#!/bin/sh
exec @l_prefix@/bin/ruby \
    @l_prefix@/lib/rake/bin/console \
    ${1+"$@"}
