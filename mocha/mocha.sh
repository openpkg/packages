#!/bin/sh
exec @l_prefix@/lib/mocha/mocha/bin/mocha ${1+"$@"}
