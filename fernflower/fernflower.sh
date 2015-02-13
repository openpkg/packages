#!/bin/sh
@l_prefix@/bin/java -Vsun-jdk \
    -jar "@l_prefix@/libexec/fernflower/fernflower.jar" \
    ${1+"$@"}
