#!/bin/sh
./src2make \
    --prefix=/cw \
    --srcdir=$HOME/work/openpkg/PKG/SRC \
    --dstdir=$HOME/work/openpkg/PKG/BIN \
    --tmpdir=/tmp/openpkg.$USER \
    --outdir=. \
    --verbose

