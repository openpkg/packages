#!/bin/sh
XAPPLRESDIR=@l_prefix@/lib/gv
export XAPPLRESDIR
exec @l_prefix@/libexec/gv/gv ${1+"$@"}
