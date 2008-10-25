#!/bin/sh

@l_prefix@/bin/java \
    -Vsun-jdk \
    -jar @l_prefix@/lib/statsvn/statsvn.jar \
    ${1+"$@"}

