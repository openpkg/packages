#!/bin/sh

#   determine Java environment
export JAVA_PLATFORM="sun-jdk"
eval `@l_prefix@/bin/java-toolkit -e`

#   execute JClazz decompiler
exec @l_prefix@/bin/java \
    -classpath "@l_prefix@/libexec/jclazz/jclazz-core.jar:@l_prefix@/libexec/jclazz/jclazz-decomp.jar" \
    ru.andrew.jclazz.decompiler.ClassDecompiler \
    ${1+"$@"}

