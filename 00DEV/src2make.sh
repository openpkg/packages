#!/bin/sh
./src2make \
    --prefix=/cw \
    --srcdir=/e/openpkg/REL/SRC \
    --dstdir=/e/openpkg/REL/BIN \
    --tmpdir=/tmp/openpkg.$USER \
    --outdir=. \
    --verbose
