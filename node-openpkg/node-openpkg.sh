#!/bin/sh
##
##  node-openpkg.sh
##

PATH=@l_prefix@/bin:$PATH
export PATH

cmd="$1"; shift

case "$cmd" in
    squeeze )
        #   reduce files
        @l_prefix@/bin/modclean -p . -n default:safe,default:caution -r -P
        ;;
    install )
        #   install files
        dst="$1"; shift
        cp -rp node_modules/* "$RPM_BUILD_ROOT$dst"
        ;;
esac

