#!/bin/sh
XAPPLRESDIR=@l_prefix@/share/gv
export XAPPLRESDIR
exec @l_prefix@/libexec/gv/gv ${1+"$@"}
