#!/bin/sh
exec @l_prefix@/lib/mocha/bin/mocha ${1+"$@"}
