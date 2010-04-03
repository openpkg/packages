#!/bin/sh
exec @l_prefix@/bin/fontforge \
    -c 'Open($1);Generate($2);Close();' \
    "$@"
