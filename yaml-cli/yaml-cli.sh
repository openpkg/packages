#!/bin/sh
NODE_PATH=@l_prefix@/lib/yaml-cli
export NODE_PATH
exec @l_prefix@/lib/yaml-cli/yaml-cli/libexec/yaml \
    ${1+"$@"}
