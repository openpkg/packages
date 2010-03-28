#!/bin/sh
exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -jar @l_prefix@/lib/xmlvm/xmlvm.jar \
    ${1+"$@"}
