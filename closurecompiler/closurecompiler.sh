#!/bin/sh
##
##  closurecompiler.sh -- Google Closure Compiler startup wrapper script
##

@l_prefix@/bin/java \
   -Vsun-jdk \
   -jar @l_prefix@/lib/closurecompiler/compiler.jar \
   ${1+"$@"}

