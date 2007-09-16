#!/bin/sh
if [ ! -d $HOME/.jxplorer ]; then
    mkdir $HOME/.jxplorer
fi
JAVA_PLATFORM="sun-jdk"
export JAVA_PLATFORM
cmd="@l_prefix@/bin/java -cp ."
for jar in \
    jars/jxplorer.jar jars/help.jar jars/jhall.jar jars/junit.jar jars/ldapsec.jar \
    jars/log4j.jar jars/dsml/activation.jar jars/dsml/commons-logging.jar \
    jars/dsml/dom4j.jar jars/dsml/jxext.jar jars/dsml/mail.jar jars/dsml/providerutil.jar \
    jars/dsml/saaj-api.jar jars/dsml/saaj-ri.jar; do
    cmd="${cmd}:${jar}"
done
cmd="$cmd -Djxplorer.config=$HOME/.jxplorer"
cmd="$cmd com.ca.directory.jxplorer.JXplorer"
if [ ".$1" != .console ]; then
    cmd="$cmd >/dev/null 2>&1"
fi
cd @l_prefix@/libexec/jxplorer
eval $cmd
