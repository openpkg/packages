#!@l_bash@
##
##  spire-tls -- SPIRE Server TLS certificate/key generation
##

cd @l_prefix@/etc/spire || exit $?

#   generate CA certificate/key pair
if [ ! -f spire-ca.crt ]; then
    (   echo "{"
        echo "    \"key\": {"
        echo "        \"algo\": \"ecdsa\","
        echo "        \"size\": 256"
        echo "    },"
        echo "    \"ca\": {"
        echo "        \"expiry\": \"87600h\","
        echo "        \"pathlen\": 1"
        echo "    },"
        echo "    \"CN\": \"CA\","
        echo "    \"names\": ["
        echo "        {"
        echo "            \"OU\": \"Certificate Authority\""
        echo "        }"
        echo "    ]"
        echo "}"
    ) | \
    @l_prefix@/bin/cfssl genkey -loglevel=4 -initca - | \
    @l_prefix@/bin/cfssl-json -bare spire-ca
    rm -f spire-ca.csr
    chmod 600 spire-ca.key
    chmod 644 spire-ca.crt
    chown @l_rusr@:@l_rgrp@ spire-ca.crt
    chown @l_rusr@:@l_rgrp@ spire-ca.key
    (   echo "{"
        echo "    \"signing\": {"
        echo "        \"profiles\": {"
        echo "            \"peer\": {"
        echo "                \"expiry\": \"87600h\","
        echo "                \"usages\": ["
        echo "                    \"signing\","
        echo "                    \"key encipherment\","
        echo "                    \"server auth\","
        echo "                    \"client auth\""
        echo "                ]"
        echo "            }"
        echo "        }"
        echo "    }"
        echo "}"
    ) >spire-ca.json
    chmod 644 spire-ca.json
    chown @l_rusr@:@l_rgrp@ spire-ca.json
fi

