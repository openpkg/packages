#!/bin/sh
LD_LIBRARY_PATH=${LD_LIBRARY_PATH-"/usr/lib:/lib"}
LD_LIBRARY_PATH=@l_prefix@/lib/cntk:$LD_LIBRARY_PATH
export LD_LIBRARY_PATH
exec @l_prefix@/libexec/cntk/cntk ${1+"$@"}
