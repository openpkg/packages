#! /bin/sh
PATH="@l_prefix@/bin:$PATH"
export PATH
XAPPLRESDIR="@l_prefix@/etc/X11/app-defaults"
export XAPPLRESDIR
exec @l_prefix@/libexec/xfig/xfig ${1+"@"}
