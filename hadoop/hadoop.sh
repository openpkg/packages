#!/bin/sh

HADOOP_HOME="@l_prefix@/libexec/hadoop"
HADOOP_CONF_DIR="@l_prefix@/etc/hadoop"
HADOOP_LOG_DIR="@l_prefix@/var/hadoop/log"
HADOOP_PID_DIR="@l_prefix@/var/hadoop/run"

export HADOOP_HOME
export HADOOP_CONF_DIR
export HADOOP_LOG_DIR
export HADOOP_PID_DIR

exec @l_prefix@/libexec/hadoop/bin/hadoop ${1+"$@"}

