#!/bin/sh
PATH="@l_prefix@/bin:$PATH"
export PATH
XUSERFILESEARCHPATH="@l_prefix@/etc/X11/app-defaults/%N"
export XUSERFILESEARCHPATH
exec @l_prefix@/libexec/xfig/xfig ${1+"$@"}
