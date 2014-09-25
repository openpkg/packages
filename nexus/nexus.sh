#!/bin/sh

cp="@l_prefix@/etc/nexus"
for jar in @l_prefix@/lib/nexus/*; do
    cp="$cp:$jar"
done
exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -Djava.net.preferIPv4Stack=true \
    -Dcom.sun.jndi.ldap.connect.pool.protocol="plain ssl" \
    -Dsun.net.inetaddr.ttl=3600 \
    -Dbasedir=@l_prefix@/lib/nexus \
    -Djava.io.tmpdir=@l_prefix@/var/nexus/tmp \
    -cp "$cp" \
    org.sonatype.nexus.bootstrap.Launcher \
    @l_prefix@/etc/nexus/jetty.xml

