#!/bin/sh
##
##  git-apache.sh -- Git integration for Apache
##

#   base configuration
vardir="@l_prefix@/var/git-apache"
htpasswd="@l_prefix@/sbin/htpasswd"
git="@l_prefix@/bin/git"

#   run-time sanity check
if [ ".`id -u`" != .0 ]; then
    echo "$0: ERROR: command requires root privileges" 1>&2
    exit 1
fi

#   command-line handling
usage () {
    echo "USAGE: $0 create  <repo-name>" 1>&2
    echo "USAGE: $0 destroy <repo-name>" 1>&2
    echo "USAGE: $0 passwd  <repo-name> <user-name> [<user-password>]" 1>&2
    exit 1
}
if [ $# -lt 2 ]; then
    usage
fi
cmd="$1";  shift
repo="$1"; shift

#   dispatch according to command...
case "$cmd" in
    create )
        #   create repository
        if [ -d "$vardir/dat/$repo.git" ]; then
            echo "$0: ERROR: repository \"$repo\" already existing -- destroy first" 1>&2
            exit 1
        fi
        echo "++ creating repository \"$repo\""
        mkdir "$vardir/dat/$repo.git"
        $git init --quiet --bare "$vardir/dat/$repo.git"
        $git config -f "$vardir/dat/$repo.git/config" http.getanyfile true
        $git config -f "$vardir/dat/$repo.git/config" http.uploadpack true
        $git config -f "$vardir/dat/$repo.git/config" http.receivepack true
        chown -R "@l_nusr@:@l_ngrp@" "$vardir/dat/$repo.git"
        touch "$vardir/etc/$repo.pwd"
        chown "@l_nusr@:@l_ngrp@" "$vardir/etc/$repo.pwd"
        (   echo "<LocationMatch \"^/git/$repo/.*git-receive-pack$\">"
            echo "    AuthUserFile $vardir/etc/$repo.pwd"
            echo "</LocationMatch>"
        ) >"$vardir/etc/$repo.conf"
        chown "@l_nusr@:@l_ngrp@" "$vardir/etc/$repo.conf"
        ;;
    destroy )
        #   destroy repository
        if [ ! -d "$vardir/dat/$repo.git" ]; then
            echo "$0: ERROR: repository \"$repo\" not existing -- create first" 1>&2
            exit 1
        fi
        echo "++ destroying repository \"$repo\""
        rm -rf "$vardir/dat/$repo.git"
        rm -f  "$vardir/etc/$repo.pwd"
        ;;
    passwd )
        #   configure access control of repository
        if [ $# -lt 1 ]; then
            usage
        fi
        username="$1"; shift
        if [ ! -d "$vardir/dat/$repo.git" ]; then
            echo "$0: ERROR: repository \"$repo\" not existing -- create first" 1>&2
            exit 1
        fi
        echo "++ setting password access for \"$repo\""
        if [ $# -eq 1 ]; then
            password="$1"
            $htpasswd -b "$vardir/etc/$repo.pwd" "$username" "$password"
        else
            $htpasswd "$vardir/etc/$repo.pwd" "$username"
        fi
        ;;
esac

