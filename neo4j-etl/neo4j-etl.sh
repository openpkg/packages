#!/bin/sh
##
##  neo4j-etl.sh -- Neo4J ETL Shell Startup Wrapper
##

exec @l_prefix@/bin/java \
    -Vsun-jdk -Xms1024m -Xmx2048m \
    -cp @l_prefix@/lib/neo4j-etl/neo4j-etl.jar \
    org.neo4j.etl.NeoIntegrationCli \
    ${1+"$@"}

