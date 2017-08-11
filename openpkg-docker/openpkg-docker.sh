#!@l_prefix@/bin/bash
##
##  openpkg-docker.sh -- OpenPKG Docker shell
##

prefix="@l_prefix@"

start () {
    echo "++ starting OpenPKG service(s)"
    $prefix/bin/openpkg rc all start
}

restart () {
    echo "++ restarting OpenPKG service(s)"
    $prefix/bin/openpkg rc all restart
}

stop () {
    echo "++ stopping OpenPKG service(s)"
    $prefix/bin/openpkg rc all stop
}

shell () {
    echo "++ entering GNU Bash shell"
    $prefix/bin/bash
    echo "++ leaving GNU Bash shell"
}

help () {
    echo "++ available OpenPKG Docker shell commands:"
    echo "-- start ..... start   all OpenPKG services"
    echo "-- restart ... restart all OpenPKG services"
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
        start | restart | stop | shell | help | quit )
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
        dispatch "$cmd"
    done
else
    echo "** entering OpenPKG Docker shell (non-interactive session, pid: $BASHPID)"
    start
    while true; do
        sleep 600
    done
fi

