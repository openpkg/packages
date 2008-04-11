#!/bin/sh
##
##  jarprocessor.sh -- Eclipse JAR Processor
##

exec @l_prefix@/bin/java \
    -jar @l_prefix@/libexec/jarprocessor/jarprocessor.jar \
    "$@"

