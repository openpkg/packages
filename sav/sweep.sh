#!/bin/sh
LD_LIBRARY_PATH="@l_prefix@/libexec/sav:/usr/lib:$LD_LIBRARY_PATH"
export LD_LIBRARY_PATH
SAV_IDE="@l_prefix@/share/sav"
export SAV_IDE
exec @l_prefix@/libexec/sav/sweep "$@"
