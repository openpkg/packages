##
##  drone-runner-docker.sh -- drone-runner-docker(8) configuration
##

GODEBUG=netdns=go
DRONE_DEBUG=true

DRONE_RPC_PROTO=http
DRONE_RPC_HOST=127.0.0.1:9000
DRONE_RPC_SECRET=the-server-secret
DRONE_RUNNER_CAPACITY=4
DRONE_RUNNER_NAME=${HOSTNAME}

