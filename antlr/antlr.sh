#!/bin/sh
##
##  antlr.sh -- ANTLR startup wrapper script
##

cp=""
for jar in \
    @l_prefix@/libexec/antlr/antlr-3.*.jar \
    @l_prefix@/libexec/antlr/stringtemplate-*.jar \
    @l_prefix@/libexec/antlr/antlr-2.*jar; do
    if [ ".$cp" = . ]; then cp="$jar"; else cp="$cp:$jar"; fi
done
@l_prefix@/bin/java \
   -Vsun-jdk \
   -cp "$cp" \
   org.antlr.Tool \
   ${1+"$@"}

