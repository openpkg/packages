#!@l_prefix@/lib/openpkg/bash @l_prefix@/etc/rc
##
##  rc.vim -- Run-Commands
##

%config
    vim_enable="$openpkg_rc_def"

%env
    if opServiceEnabled vim; then
        EDITOR="@l_prefix@/bin/vim"
        export EDITOR
        VISUAL="@l_prefix@/bin/vim"
        export VISUAL
    fi

