#!/bin/sh

if [ $# -ne 1 ]; then
    echo "Usage: fasttext-lid <filename>|-"
    exit 1
fi

@l_prefix@/bin/fasttext \
    predict-prob \
    @l_prefix@/share/fasttext/lid.176.ftz \
    "$1" 1 | \
    sed -e 's;^__label__;;'

