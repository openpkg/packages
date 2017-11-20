#!@l_bash@

#   loop forever on the terminal
while true; do
    #   show the usual banner
    clear
    echo ""

    #   provide authentication prompts
    read -p "Login: " -e login
    if [ ".$login" = . ]; then
        sleep 2
        continue
    fi

    #   login to localhost
    ssh -q \
        -o "UserKnownHostsFile /dev/null" \
        -o "CheckHostIP no" \
        -o "StrictHostKeyChecking no" \
        -l "$login" \
        localhost
done

