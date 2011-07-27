#!/bin/sh

exec @l_prefix@/bin/java \
    -jar @l_prefix@/lib/tika/tika.jar \
    ${1+"$@"}

