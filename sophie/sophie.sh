#!/bin/sh
LD_LIBRARY_PATH="@l_prefix@/lib/sav:${LD_LIBRARY_PATH:-/usr/lib}"
export LD_LIBRARY_PATH
exec @l_prefix@/libexec/sophie/sophie ${1+"$@"}
