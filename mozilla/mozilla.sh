#!/bin/sh
cd @l_prefix@/lib/mozilla
exec ./mozilla ${1+"$@"}
