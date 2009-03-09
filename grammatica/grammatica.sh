#!/bin/sh
##
##  grammatica.sh -- Grammatica command line interface
##

@l_prefix@/bin/java \
    -Vsun-jdk \
    -jar @l_prefix@/libexec/grammatica/grammatica.jar \
    ${1+"$@"}

