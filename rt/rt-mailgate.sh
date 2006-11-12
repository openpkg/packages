#!/bin/sh
PERL5LIB='@l_prefix@/libexec/rt'
export PERL5LIB
exec @l_prefix@/libexec/rt/tools/rt-mailgate ${1+"$@"}
