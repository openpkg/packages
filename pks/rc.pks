#!@l_prefix@/lib/openpkg/bash @l_prefix@/etc/rc
##
##  rc.pks -- Run-Commands
##

%config
    pks_enable="$openpkg_rc_def"
    pks_log_prolog="true"
    pks_log_epilog="true"
    pks_log_numfiles="10"
    pks_log_minsize="1M"
    pks_log_complevel="9"

%start -p 200 -u @l_rusr@
    rcService pks enable yes || exit 0
    (nohup @l_prefix@/sbin/pksd \
        @l_prefix@/etc/pks/pksd.conf \
        </dev/null >/dev/null 2>&1 &) >/dev/null 2>&1
    sleep 2
    (nohup @l_prefix@/bin/pks-queue-run \
        @l_prefix@/etc/pks/pksd.conf \
        </dev/null >/dev/null 2>&1 &
     echo "$!" >@l_prefix@/var/pks/pks-queue-run.pid ) >/dev/null 2>&1

%stop -p 200 -u @l_rusr@
    rcService pks enable yes || exit 0
    @l_prefix@/bin/pksdctl @l_prefix@/var/pks/pksd.ctl shutdown
    if [ -f @l_prefix@/var/pks/pks-queue-run.pid ]; then
        kill `cat @l_prefix@/var/pks/pks-queue-run.pid` >/dev/null 2>&1
        rm -f @l_prefix@/var/pks/pks-queue-run.pid
    fi

%daily -u @l_rusr@
    rcService pks enable yes || exit 0
    shtool rotate -f \
        -n ${pks_log_numfiles} -s ${pks_log_minsize} -d \
        -z ${pks_log_complevel} -o @l_rusr@ -g @l_rgrp@ -m 644 \
        -P "${pks_log_prolog}" \
        -E "${pks_log_epilog}" \
        @l_prefix@/var/pks/pks.log

