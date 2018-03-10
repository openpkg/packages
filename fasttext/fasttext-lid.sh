#!/bin/sh

#   sanity check usage
if [ $# -ne 1 ]; then
    echo "Usage: fasttext-lid <filename>|-"
    exit 1
fi
input="$1"

#   determine model to use
model_bin="@l_prefix@/share/fasttext/lid.176.bin"
model_ftz="@l_prefix@/share/fasttext/lid.176.ftz"
if [ -f "$model_bin" ]; then
    model="$model_bin"
else
    model="$model_ftz"
fi

#   predict the language
@l_prefix@/bin/fasttext predict-prob "$model" "$input" 1 | \
    sed -e 's;^__label__;;'

