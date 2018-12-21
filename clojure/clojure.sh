#!/bin/sh
@l_prefix@/bin/java \
    -classpath @l_prefix@/libexec/clojure/jline.jar:@l_prefix@/libexec/clojure/clojure.jar:@l_prefix@/libexec/clojure/spec.alpha.jar \
    jline.ConsoleRunner \
    clojure.main \
    ${1+"$@"}
