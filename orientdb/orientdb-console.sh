#!/bin/sh
exec @l_prefix@/bin/java -client -jar @l_prefix@/lib/orientdb/orient-database-tools.jar "$@"
