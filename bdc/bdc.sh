#!/bin/sh
BDENG_PATH=@l_prefix@/lib/bdc/
export BDENG_PATH
exec @l_prefix@/lib/bdc/bdc ${1+"$@"}
