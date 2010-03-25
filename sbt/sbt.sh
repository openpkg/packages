#!/bin/sh
##
##  sbt.sh -- SBT CLI wrapper
##

exec @l_prefix@/bin/java \
    -jar @l_prefix@/libexec/sbt/sbt.jar \
    -Vsun-jdk \
    -Xms512m -Xmx1024m \
    ${1+"$@"}

