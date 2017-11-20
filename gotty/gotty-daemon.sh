#!@l_bash@

#   the checkpassword-pam(8) utility requires root privileges
if [ ".`id -u`" != .0 ]; then
    echo "ERROR: has to be executed with root privileges" 2>&1
    exit 1
fi

#   execute: gotty -> gotty-login -> tmux -> shell
exec env -i \
    PATH="@l_prefix@/bin:@l_prefix@/sbin:/usr/bin:/usr/sbin:/bin:/sbin" \
    MANPATH="@l_prefix@/man:/usr/share/man" \
    TERM="xterm" \
    @l_prefix@/bin/gotty "$@" --permit-write --reconnect \
        @l_prefix@/sbin/gotty-login \
            @l_prefix@/bin/tmux -l new-session -A -s gotty

