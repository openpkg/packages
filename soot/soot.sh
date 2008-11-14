#!/bin/sh
exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -cp @l_prefix@/libexec/soot/soot.jar \
    soot.Main \
    ${1+"$@"}
