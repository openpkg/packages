#!/bin/sh
exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -cp @l_prefix@/libexec/jasmin/jasmin.jar:@l_prefix@/libexec/jasmin/java_cup.jar \
    jasmin.Main \
    ${1+"$@"}
