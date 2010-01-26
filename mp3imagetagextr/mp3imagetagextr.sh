#!/bin/sh
##
##  mp3imagetagextr.sh -- startup wrapper script
##

@l_prefix@/bin/java \
   -Vsun-jdk \
   -cp @l_prefix@/lib/mp3imagetagextr/mp3tag.jar:@l_prefix@/lib/mp3imagetagextr/mp3imagetagextr.jar \
   com.revasoft.jmp3tagextractor.Mp3ImageTagExtractor \
   ${1+"$@"}

