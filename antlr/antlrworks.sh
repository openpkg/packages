#!/bin/sh
##
##  antlrworks.sh -- ANTLRWorks startup wrapper script
##

@l_prefix@/bin/java \
   -Vsun-jdk \
   -jar @l_prefix@/libexec/antlr/antlrworks-*.jar \
   ${1+"$@"}

