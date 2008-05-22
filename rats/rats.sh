#!/bin/sh
##
##  rats.sh -- Rats! startup wrapper script
##

@l_prefix@/bin/java \
   -Vsun-jdk \
   -cp @l_prefix@/libexec/rats/xtc-*.jar \
   xtc.parser.Rats
   ${1+"$@"}

