#!/bin/sh

classpath=""
for jar in @l_prefix@/lib/pdfsam/*.jar; do
    if [ ".$classpath" != . ]; then
        classpath="${classpath}:"
    fi
    classpath="${classpath}${jar}"
done

exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -classpath "$classpath" \
    org.pdfsam.console.ConsoleClient \
    ${1+"$@"}

