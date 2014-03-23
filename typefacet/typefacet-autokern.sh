#!/bin/sh

PYTHONPATH="@l_prefix@/lib/typefacet/main"
PYTHONPATH="$PYTHONPATH:@l_prefix@/lib/typefacet/deps/PyYAML/lib"
PYTHONPATH="$PYTHONPATH:@l_prefix@/lib/typefacet/deps/RoboFab/Lib"
PYTHONPATH="$PYTHONPATH:@l_prefix@/lib/typefacet/deps/FontTools/Lib"
PYTHONPATH="$PYTHONPATH:@l_prefix@/lib/typefacet/deps/DialogKit/Lib"
PYTHONPATH="$PYTHONPATH:@l_prefix@/lib/typefacet/deps/Vanilla/Lib"
PYTHONPATH="$PYTHONPATH:@l_prefix@/lib/typefacet/deps/argparse"
PYTHONPATH="$PYTHONPATH:@l_prefix@/lib/typefacet/deps/svgwrite"
PYTHONPATH="$PYTHONPATH:@l_prefix@/lib/typefacet/deps/pystache/pystache"
export PYTHONPATH

@l_prefix@/bin/python \
    @l_prefix@/lib/typefacet/main/autokern/Autokern.py \
    ${1+"$@"}

