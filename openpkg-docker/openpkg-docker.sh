#!@l_prefix@/bin/bash
##
##  openpkg-docker.sh -- OpenPKG Docker shell
##

prefix="@l_prefix@"

if [ -f "$prefix/etc/openpkg-docker/local.sh" ]; then
    source "$prefix/etc/openpkg-docker/local.sh"
fi

start () {
    echo "++ starting OpenPKG service(s)"
    if [ ".$(type -t start_before)" = .function ]; then
        start_before
    fi
    $prefix/bin/openpkg rc all start
    if [ ".$(type -t start_after)" = .function ]; then
        start_after
    fi
}

stop () {
    echo "++ stopping OpenPKG service(s)"
    if [ ".$(type -t stop_before)" = .function ]; then
        stop_before
    fi
    $prefix/bin/openpkg rc all stop
    if [ ".$(type -t stop_after)" = .function ]; then
        stop_after
    fi
}

shell () {
    echo "++ entering GNU Bash shell"
    if [ ".$(type -t shell_before)" = .function ]; then
        shell_before
    fi
    $prefix/bin/bash
    if [ ".$(type -t shell_after)" = .function ]; then
        shell_after
    fi
    echo "++ leaving GNU Bash shell"
}

help () {
    echo "++ available OpenPKG Docker shell commands:"
    echo "-- start ..... start   all OpenPKG services"
    echo "-- stop ...... stop    all OpenPKG services"
    echo "-- shell ..... enter GNU Bash shell"
    echo "-- quit ...... quit from this shell"
    echo "-- help ...... display this help message"
}

quit () {
    echo "** leaving OpenPKG Docker shell"
    exit 0
}

trap "stop; quit" HUP INT QUIT TERM

dispatch () {
    cmd="$1"
    case "$cmd" in
        start | stop | shell | help | quit )
            eval "$cmd"
            ;;
        * )
            echo "** ERROR: invalid command \"$cmd\""
            ;;
    esac
}

if [ $# -ge 1 ]; then
    cmd="$1"
    shift
    echo "** entering OpenPKG Docker shell (one-time command \"$cmd\", pid: $BASHPID)"
    dispatch "$cmd"
elif tty -s; then
    echo "** entering OpenPKG Docker shell (interactive session, pid: $BASHPID)"
    start
    help
    while true; do
        read -e -p ">> " cmd
        if [ ".$cmd" = . ]; then
            continue
        fi
        if [ ".$cmd" = .quit ]; then
            stop
        fi
        dispatch "$cmd"
    done
else
    echo "** entering OpenPKG Docker shell (non-interactive session, pid: $BASHPID)"
    start
    while true; do
        sleep 600
    done
fi

