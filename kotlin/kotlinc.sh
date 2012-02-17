#!/bin/sh

cp=""
for file in @l_prefix@/lib/kotlin/*.jar; do
    if [ ".$cp" = . ]; then
        cp="$file"
    else
        cp="$cp:$file"
    fi
done

exec @l_prefix@/bin/java \
    -Vsun-jdk -Xmx256M -Xms32M -cp "$cp" \
    org.jetbrains.jet.cli.KotlinCompiler \
    ${1+"$@"}

