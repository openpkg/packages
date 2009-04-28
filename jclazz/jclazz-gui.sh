#!/bin/sh

#   determine Java environment
export JAVA_PLATFORM="sun-jdk"
eval `@l_prefix@/bin/java-toolkit -e`

#   execute JClazz decompiler
exec @l_prefix@/bin/java \
    -jar @l_prefix@/libexec/jclazz/jclazz-gui.jar \
    ${1+"$@"}

