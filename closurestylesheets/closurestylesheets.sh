#!/bin/sh
##
##  closurestylessheets.sh -- Google Closure Stylesheets startup wrapper script
##

@l_prefix@/bin/java \
   -Vsun-jdk \
   -jar @l_prefix@/lib/closurestylesheets/closure-stylesheets.jar \
   ${1+"$@"}

