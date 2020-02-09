#!/bin/sh
##
##  dependency-check.sh -- Dependency Check startup wrapper script
##

eval `JAVA_PLATFORM="sun-jdk" @l_prefix@/bin/java-toolkit -e`
exec @l_prefix@/libexec/dependency-check/bin/dependency-check.sh ${1+"$@"}

