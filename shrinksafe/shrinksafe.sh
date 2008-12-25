#!/bin/sh
##
##  shrinksafe.sh -- ShrinkSafe startup wrapper script
##

@l_prefix@/bin/java \
   -Vsun-jdk \
   -cp @l_prefix@/lib/shrinksafe/js.jar \
   -jar @l_prefix@/lib/shrinksafe/shrinksafe.jar \
   ${1+"$@"}

