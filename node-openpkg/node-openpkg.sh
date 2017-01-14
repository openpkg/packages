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
        level="default:safe,default:caution"
        if [ ".$1" != . ]; then
            level="$1"
        fi
        @l_prefix@/bin/modclean -p . -n "$level" -r -P
        ;;
    install )
        #   install files
        dst="$1"
        if [ ".$dst" = . ]; then
            echo "node-openpkg: ERROR: missing destination directory" 1>&2
            exit 1
        fi
        cp -rp node_modules/* "$RPM_BUILD_ROOT$dst"
        ;;
esac

