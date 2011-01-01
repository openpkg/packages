#!/bin/sh
##
##  neo4j-server.sh -- Neo4J Server Startup Wrapper
##

cp=""
for file in \
    @l_prefix@/lib/neo4j/common/*.jar \
    @l_prefix@/lib/neo4j/server/*.jar \
    @l_prefix@/lib/neo4j/plugin/*.jar; do
    if [ -f $file ]; then
        if [ ".$cp" = . ]; then
            cp="$file"
        else
            cp="$cp:$file"
        fi
    fi
done

NEO4J_HOME=@l_prefix@/var/neo4j
export NEO4J_HOME
cd $NEO4J_HOME

exec @l_prefix@/bin/java \
    -Vsun-jdk -Xmx512 -cp "$cp" \
    -Dorg.neo4j.server.properties=@l_prefix@/etc/neo4j/neo4j-server.properties \
    -Dlog4j.configuration=file:@l_prefix@/etc/neo4j/neo4j-log4j.properties \
    org.neo4j.server.BootStrapper \
    ${1+"$@"}

#    org.neo4j.server.NeoServer \

