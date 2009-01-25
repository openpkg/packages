#!/bin/sh
##
##  x509-util.sh -- X.509 Certificate Generation Utility
##  Copyright (c) 2007-2009 Ralf S. Engelschall <rse@engelschall.com>
##
##  This program is free software; you can redistribute it and/or modify
##  it under the terms of the GNU General Public License as published by
##  the Free Software Foundation; either version 2 of the License, or
##  (at your option) any later version.
##
##  This program is distributed in the hope that it will be useful,
##  but WITHOUT ANY WARRANTY; without even the implied warranty of
##  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
##  General Public License for more details.
##
##  You should have received a copy of the GNU General Public License
##  along with this program; if not, write to the Free Software
##  Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307,
##  USA, or contact Ralf S. Engelschall <rse@engelschall.com>.
##

# configuration
prefix="${1-/openpkg}"
tag="${2-snakeoil}"
password="${3-snakeoil}"
domain="${4-snakeoil.invalid}"
organization="${5-Snakeoil Corporation}"
lifetime="${6-3650}"
num_server="${7-2}"
num_client="${8-4}"
num_object="${9-4}"

# display processing information
echo "++ creating CSP environment"

# create CSP environment
rm -rf etc csp
ln -s $prefix/etc/csp etc
mkdir csp
$prefix/bin/csp $tag create
mkdir dat 2>/dev/null || true

# optionally adjust configuration
$prefix/bin/shtool subst -q \
    -e "s;example\\.com;$domain;g" \
    csp/$tag/extensions.conf

# display processing information
echo "++ generate CA private key and certificate"

# generate CA private key and certificate
$prefix/bin/csp $tag init \
    --keysize=4096 --keypass=$password --type=ca --days=$lifetime \
    "CN=Certificate Authority (CA), OU=Certification Department, O=$organization"
idx=0

# make all files available under common path
echo "-- $tag-ca.key.pem"
cp csp/$tag/private/ca.key dat/$tag-ca.key.pem
echo "-- $tag-ca.crt.pem"
cp csp/$tag/ca.crt dat/$tag-ca.crt.pem 

# provide textual presentations
echo "-- $tag-ca.key.txt"
$prefix/bin/openssl rsa \
    -in dat/$tag-ca.key.pem -passin pass:$password \
    -out dat/$tag-ca.key.txt \
    -noout -text
echo "-- $tag-ca.crt.txt"
$prefix/bin/openssl x509 \
    -in dat/$tag-ca.crt.pem \
    -out dat/$tag-ca.crt.txt \
    -noout -text

# generate regular private keys and certificates
for type in server client object; do
    eval "max=\$num_$type"
    i=1
    while [ $i -le $max ]; do
        # determine name
        name="$type"
        if [ $max -gt 1 ]; then
            name="$name$i"
        fi
        i=`expr $i + 1`

        echo "++ generate $type private key and certificate"

        # generate private key and certificate request
        echo "-- $tag-$name.key.pem"
        department=`perl -e 'printf("%s%s", uc(substr($ARGV[0], 0, 1)), substr($ARGV[0], 1));' $type`
        keysize=1024; if [ ".$type" = .server ]; then keysize=2048; fi
        $prefix/bin/csp $tag request \
            --csrfile=dat/$tag-$name.csr.pem \
            --keyfile=dat/$tag-$name.key.pem \
            --keysize=$keysize --keypass=$password \
            "CN=$name.$domain, OU=$department, O=$organization"

        # generate server certificate
        echo "-- $tag-$name.crt.pem"
        echo "y" | $prefix/bin/csp $tag sign \
            --csrfile=dat/$tag-$name.csr.pem \
            --type=$type --days=$lifetime --capass=$password >/dev/null

        # cleanup by removing certificate request
        rm -f dat/$tag-$name.csr.pem

        # make all files available under common path
        idx=`expr $idx + 1`
        cp  csp/$tag/certs/`echo . | awk '{ printf("%02X", idx); }' idx=$idx`.pem \
            dat/$tag-$name.crt.pem

        # provide textual presentations
        echo "-- $tag-$name.key.txt"
        $prefix/bin/openssl rsa \
            -in dat/$tag-$name.key.pem -passin pass:$password \
            -out dat/$tag-$name.key.txt \
            -noout -text
        echo "-- $tag-$name.crt.txt"
        $prefix/bin/openssl x509 \
            -in dat/$tag-$name.crt.pem \
            -out dat/$tag-$name.crt.txt \
            -noout -text

        # make server private key insecure but necessarily unprotected
        # for unattended use by a server daemon
        if [ ".$type" = .server ]; then
            $prefix/bin/openssl rsa \
                -in  dat/$tag-$name.key.pem -passin pass:$password \
                -out dat/$tag-$name.key.pem.new 2>/dev/null
            mv  dat/$tag-$name.key.pem.new \
                dat/$tag-$name.key.pem
        fi
    done
done

# cleanup
rm -rf etc csp

