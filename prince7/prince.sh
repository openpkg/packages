#!/bin/sh
exec @l_prefix@/libexec/prince/prince \
    --prefix="@l_prefix@/lib/prince" \
    ${1+"$@"}
