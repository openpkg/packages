#!/bin/sh
LD_LIBRARY_PATH="@l_prefix@/lib/neko:/usr/lib:/lib"
export LD_LIBRARY_PATH
exec @l_prefix@/libexec/neko/@tool@ ${1+"$@"}
