#!/bin/sh
##
##  antlr.sh -- ANTLR startup wrapper script
##

@l_prefix@/bin/java \
   -Vsun-jdk \
   -cp @l_prefix@/libexec/antlr/antlr-3.*-complete.jar \
   org.antlr.Tool \
   ${1+"$@"}

