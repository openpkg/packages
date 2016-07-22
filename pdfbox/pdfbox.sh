#!/bin/sh

exec @l_prefix@/bin/java \
    -jar @l_prefix@/lib/pdfbox/pdfbox.jar \
    ${1+"$@"}

