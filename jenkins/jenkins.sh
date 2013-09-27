#!/bin/sh

HOME=@l_prefix@/var/jenkins/tmp
export HOME
exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -Djava.io.tmpdir=@l_prefix@/var/jenkins/tmp \
    -DJENKINS_HOME=@l_prefix@/var/jenkins/wrk \
    -jar @l_prefix@/lib/jenkins/jenkins.war \
    ${1+"$@"}

