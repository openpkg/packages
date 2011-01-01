#!/bin/sh
##
##  neo4j-shell.sh -- Neo4J Client Shell Startup Wrapper
##

cp=""
for file in @l_prefix@/lib/neo4j/*.jar; do
    if [ ".$cp" = . ]; then
        cp="$file"
    else
        cp="$cp:$file"
    fi
done

exec @l_prefix@/bin/java \
    -Vsun-jdk -Xmx512 -cp "$cp" \
    -Dapp.name="neo4j-server" \
    -Dapp.pid="$$" \
    -Dapp.repo="@l_prefix@/lib/neo4j" \
    org.neo4j.shell.StartClient \
    ${1+"$@"}

