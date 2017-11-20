#!@l_bash@

#   take given hostname
hostname="localhost"
if [ $# -ge 1 ]; then
    hostname="$1"
    shift
fi

#   loop forever on the terminal
while true; do
    #   show the usual banner
    clear
    echo ""
    echo "$hostname (GoTTY/SSH)"
    echo ""

    #   provide authentication prompts
    read -p "Login: " -e login
    if [ ".$login" = . ]; then
        sleep 2
        continue
    fi

    #   login to host
    ssh -q \
        -t \
        -o "UserKnownHostsFile /dev/null" \
        -o "CheckHostIP no" \
        -o "StrictHostKeyChecking no" \
        -l "$login" \
        $hostname \
        "$@"
done

