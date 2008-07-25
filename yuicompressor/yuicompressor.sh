#!/bin/sh
##
##  yuicompressor.sh -- YuiCompressor startup wrapper script
##

@l_prefix@/bin/java \
   -Vsun-jdk \
   -jar @l_prefix@/lib/yuicompressor/yuicompressor.jar \
   ${1+"$@"}

