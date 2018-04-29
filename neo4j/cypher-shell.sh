#!/bin/sh
##
##  cypher-shell.sh -- Neo4J Cypher Shell Startup Wrapper
##

exec @l_prefix@/bin/java \
    -Vsun-jdk -Xms1024m -Xmx2048m -cp "$cp" \
    -jar @l_prefix@/lib/neo4j/client/cypher-shell-all.jar \
    ${1+"$@"}

