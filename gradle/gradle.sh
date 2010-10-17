#!/bin/sh
##
##  gradle.sh -- Gradle startup script
##

eval `@l_prefix@/bin/java-toolkit -e`
exec @l_prefix@/bin/java \
    -Xmx512 \
    -cp @l_prefix@/lib/gradle/gradle-launcher-[0-9]*.jar \
    -Dgradle.home="@l_prefix@/lib/gradle" \
    -Dtools.jar="$JAVA_HOME/lib/tools.jar" \
    org.gradle.launcher.GradleMain \
    ${1+"$@"}

