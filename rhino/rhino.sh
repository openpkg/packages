#!/bin/sh
exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -jar @l_prefix@/lib/rhino/js.jar \
    ${1+"$@"}
