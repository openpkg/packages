#!/bin/sh
##
##  bnd.sh -- Bnd wrapper frontend
##

#   determine Java environment
export JAVA_PLATFORM="sun-jdk"
eval `@l_prefix@/bin/java-toolkit -e`

#   execute Bnd
exec @l_prefix@/bin/java \
    -jar @l_prefix@/libexec/bnd/bnd.jar \
    "$@"

