#!/bin/sh
##
##  supose.sh -- SupoSE CLI wrapper
##

exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -jar @l_prefix@/libexec/supose/supose.jar \
    ${1+"$@"}

