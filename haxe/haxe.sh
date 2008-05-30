#!/bin/sh
HAXE_LIBRARY_PATH="@l_prefix@/lib/haxe"
export HAXE_LIBRARY_PATH
@l_prefix@/libexec/haxe/haxe ${1+"$@"}
