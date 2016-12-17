#!/bin/sh

@l_prefix@/bin/java \
    -Vsun-jdk \
    -Xmx1024m \
    -Djava.awt.headless=true \
    -jar @l_prefix@/lib/plantuml/plantuml.jar \
    ${1+"$@"}

