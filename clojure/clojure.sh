#!/bin/sh
@l_prefix@/bin/java \
    -classpath @l_prefix@/libexec/clojure/clojure.jar:@l_prefix@/libexec/clojure/jline.jar \
    jline.ConsoleRunner \
    clojure.lang.Repl
