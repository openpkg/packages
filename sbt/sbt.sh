#!/bin/sh
##
##  sbt.sh -- SBT CLI wrapper
##

exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -Xms512m \
    -Xmx1024m \
    -Xss1M \
    -XX:+CMSClassUnloadingEnabled \
    -XX:MaxPermSize=256m \
    -Dfile.encoding=UTF8 \
    -jar @l_prefix@/libexec/sbt/sbt.jar \
    ${1+"$@"}

