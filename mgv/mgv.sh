#!/bin/sh
PATH="@l_prefix@/bin:$PATH"
export PATH
XAPPLRESDIR=@l_prefix@/share/mgv
export XAPPLRESDIR
exec @l_prefix@/libexec/mgv/mgv ${1+"$@"}
