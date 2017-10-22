#!/bin/sh
##
##  bm(1) -- minimum Unix shell command bookmarking utility
##

#   find all run-command files
rcfiles=""
dir=`pwd`
homedir=`cd $HOME && pwd`
homeseen=0
while [ ".$dir" != ./ ]; do
    if [ -f "$dir/.bmrc" ]; then
        if [ ".$rcfiles" = . ]; then
            rcfiles="$dir/.bmrc"
        else
            rcfiles="$rcfiles $dir/.bmrc"
        fi
        if [ ".$dir" = ".$homedir" ]; then
            homeseen=1
        fi
    fi
    dir=`cd $dir/..; pwd`
done
if [ ".$homeseen" = .0 -a -f "$HOME/.bmrc" ]; then
    if [ ".$rcfiles" = . ]; then
        rcfiles="$HOME/.bmrc"
    else
        rcfiles="$rcfiles $HOME/.bmrc"
    fi
fi
if [ ".$rcfiles" = . ]; then
    echo "bm: ERROR: no .bmrc files found at all" 2>&1
    exit 1
fi

#   display the run-command files in concatenated way
display () {
    cat $rcfiles | sed -e '/^ *#.*/d' -e '/^ *$/d'
}

#   interactively select lines
select () {
    fzf --no-sort \
        --no-mouse \
        --height=5 \
        --reverse \
        --prompt='$ ' \
        --color=bw \
        --no-bold \
        --inline-info \
        --history="$HOME/.bmhistory" \
        --bind="ctrl-k:kill-line" \
        "$@"
}

#   dispatch according to commmand-line argument
if [ ".$1" != . ]; then
    #   locate bookmark (with preselection by pattern)
    cmd=`display | select -q "$1"`
else
    #   locate bookmark
    cmd=`display | select`
fi

#   execute selected command
if [ ".$cmd" != . ]; then
    echo "\$ $cmd"
    eval "$cmd"
fi

