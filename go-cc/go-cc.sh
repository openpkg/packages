#!/bin/sh
exec @CC@ @CFLAGS@ @CPPFLAGS@ @LDFLAGS@ ${1+"$@"}
