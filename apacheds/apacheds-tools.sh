#!/bin/sh
exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -jar @l_prefix@/libexec/apacheds/apacheds-tools.jar \
    ${1+"$@"}
