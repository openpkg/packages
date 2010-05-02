#!/bin/sh
##
##  sbt.sh -- SBT CLI wrapper
##

exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -jar @l_prefix@/libexec/sbt/sbt.jar \
    -Xms512m -Xmx1024m \
    ${1+"$@"}

