#!@l_prefix@/lib/openpkg/bash @l_prefix@/etc/rc
##
##  rc.pks -- Run-Commands for PKS Daemon
##

%config
    pks_enable="yes"

%start -p 200 -u @l_rusr@
    opServiceEnabled pks || exit 0
    @l_prefix@/sbin/pksd @l_prefix@/etc/pks/pksd.conf
    (sleep 4; @l_prefix@/bin/pks-queue-run @l_prefix@/etc/pks/pksd.conf) \
        </dev/null >/dev/null 2>&1 &

%stop -p 200 -u @l_rusr@
    opServiceEnabled pks || exit 0
    @l_prefix@/bin/pksdctl @l_prefix@/var/pks/pksd.ctl shutdown

