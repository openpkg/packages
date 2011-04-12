#!/bin/sh
##
##  gradle.sh -- Gradle startup script
##

eval `@l_prefix@/bin/java-toolkit -e`

GRADLE_HOME="@l_prefix@/lib/gradle"
export GRADLE_HOME

exec @l_prefix@/bin/java \
    -Xmx512m \
    -cp $GRADLE_HOME/lib/gradle-launcher-*.jar \
    -Dorg.gradle.appname="gradle" \
    org.gradle.launcher.GradleMain \
    ${1+"$@"}

