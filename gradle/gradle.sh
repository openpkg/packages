#!/bin/sh
##
##  gradle.sh -- Gradle startup script
##

eval `@l_prefix@/bin/java-toolkit -e`
cp=""
for jar in @l_prefix@/lib/gradle/*.jar; do
    if [ ".$cp" = . ]; then
        cp="$jar"
    else
        cp="$cp:$jar";
    fi
done
exec @l_prefix@/bin/java \
    -Xmx512 \
    -cp "$cp" \
    -Dgradle.home="@l_prefix@/lib/gradle" \
    -Dtools.jar="$JAVA_HOME/lib/tools.jar" \
    org.gradle.BootstrapMain \
    ${1+"$@"}

