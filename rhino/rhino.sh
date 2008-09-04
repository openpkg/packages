#!/bin/sh
exec @l_prefix@/bin/java \
    -Vsun-jdk \
    -cp @l_prefix@/lib/rhino/js.jar \
    org.mozilla.javascript.tools.shell.Main \
    ${1+"$@"}
