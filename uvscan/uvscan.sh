#!/bin/sh
LD_LIBRARY_PATH="@l_prefix@/libexec/uvscan:/usr/lib:$LD_LIBRARY_PATH"
export LD_LIBRARY_PATH
exec @l_prefix@/libexec/uvscan/uvscan \
    --data-directory @l_prefix@/var/uvscan/data "$@"
