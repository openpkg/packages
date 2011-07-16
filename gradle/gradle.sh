#!/bin/sh
##
##  gradle.sh -- Gradle startup script
##

eval `@l_prefix@/bin/java-toolkit -e`

GRADLE_HOME="@l_prefix@/lib/gradle"
export GRADLE_HOME
GRADLE_APP_BASE_NAME="gradle"
export GRADLE_APP_BASE_NAME

exec @l_prefix@/bin/java \
    -Xmx512m \
    $JAVA_OPTS \
    $GRADLE_OPTS \
    -cp $GRADLE_HOME/lib/gradle-launcher-*.jar \
    -Dorg.gradle.appname="$GRADLE_APP_BASE_NAME" \
    org.gradle.launcher.GradleMain \
    ${1+"$@"}

