#!@l_bash@

#   the checkpassword-pam(8) utility requires root privileges
if [ ".`id -u`" != .0 ]; then
    echo "ERROR: has to be executed with root privileges" 2>&1
    exit 1
fi

#   loop forever on the terminal
while true; do
    #   show the usual banner
    clear
    echo ""
    echo "`hostname` (`uname -s`/`uname -m`) [`tty`]"
    echo ""

    #   provide authentication prompts
    read -p "Login: " -e login
    read -p "Password: " -e -s password
    echo ""

    #   perform authentication via PAM facility
    tmpfile="/tmp/gotty-login.$$"
    echo -e "${login}\0${password}\0-\0" >$tmpfile
    @l_prefix@/sbin/checkpassword-pam -s sshd --stdout -- "$@" 3< $tmpfile
    if [ $? -ne 0 ]; then
        echo "ERROR: authentication failed" 2>&1
        sleep 2
    fi

    #   cleanup
    rm -f $tmpfile
done

