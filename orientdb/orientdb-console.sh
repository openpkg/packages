#!/bin/sh
exec @l_prefix@/bin/java -client -jar @l_prefix@/lib/orientdb/orientdb-tools.jar "$@"
