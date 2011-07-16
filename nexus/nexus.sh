#!/bin/sh

cp="@l_prefix@/lib/nexus/lib/plexus-classworlds-2.4.jar"
cp="$cp:@l_prefix@/etc/nexus"
exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -Dsun.net.inetaddr.ttl=3600 \
    -Dbasedir=@l_prefix@/lib/nexus \
    -Djava.io.tmpdir=@l_prefix@/var/nexus/tmp \
    -cp "$cp" \
    org.codehaus.plexus.classworlds.launcher.Launcher \
    ${1+"$@"}

