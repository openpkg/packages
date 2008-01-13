#!/bin/sh
##
##  supose.sh -- SupoSE CLI wrapper
##

CP=""
for jar in @l_prefix@/libexec/supose/*.jar; do
    [ ".$CP" != . ] && CP="$CP:"
    CP="$CP$jar"
done
exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -cp "$CP" \
    com.soebes.supose.cli.SuposeCLI \
    ${1+"$@"}

