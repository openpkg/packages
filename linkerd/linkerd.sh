#!/bin/sh

#   determine Java environment
export JAVA_PLATFORM="sun-jdk"
eval `@l_prefix@/bin/java-toolkit -e`

#   pass-through execution
exec @l_prefix@/bin/java -jar \
    @l_prefix@/libexec/linkerd/linkerd.jar \
    ${1+"$@"}

