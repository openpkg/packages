#!/bin/sh
##
##  neo4j-admin-password.sh -- set initial Neo4J admin password
##

su - @l_rusr@ -c \
    "LC_CTYPE=C; export LC_CTYPE; umask 077; \
    @l_prefix@/bin/neo4j-admin set-initial-password \"$1\""

