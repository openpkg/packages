#!/bin/sh
##
##  sbt.sh -- SBT CLI wrapper
##

exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -jar @l_prefix@/libexec/sbt/sbt.jar \
    -Dfile.encoding=UTF8 \
    -Xms512m \
    -Xmx1024m \
    -Xss1M \
    -XX:+CMSClassUnloadingEnabled \
    -XX:MaxPermSize=256m \
    ${1+"$@"}

