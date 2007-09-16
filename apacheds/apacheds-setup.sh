#!/bin/sh
##
##  apacheds-setup.sh -- change the ApacheDS "admin" password
##

#   command line argument
if [ $# -ne 1 ]; then
    echo "USAGE: apacheds-password <new-admin-password>" 1>&2
    exit 1
fi
password="$1"

#   make sure OpenLDAP ldapmodify(1) is available
if [ ! -x @l_prefix@/bin/ldapmodify ]; then
    echo "$0:ERROR: sorry, automatic modification of the ApacheDS \"admin\" password" 1>&2
    echo "$0:ERRRO: requires the OpenLDAP ldapmodify(1) client utility to be available." 1>&2
    exit 1
fi

#   change password in database by preparing an LDIF file
#   which is loading and removed on server startup
(   echo "dn: uid=admin,ou=system"
    echo "changetype: modify"
    echo "replace: userPassword"
    echo "userPassword: $password"
) | @l_prefix@/bin/ldapmodify \
    -h 127.0.0.1 -p 10389 \
    -D uid=admin,ou=system \
    -x -w "secret"

#   change stored password in server startup configuration
sed -e "s;\(<prop key=\"java\.naming\.security\.credentials\">\)[^>]*\(</prop>\);\1$password\2;" \
    <@l_prefix@/etc/apacheds/server.xml >@l_prefix@/etc/apacheds/server.xml.new && \
cp @l_prefix@/etc/apacheds/server.xml.new @l_prefix@/etc/apacheds/server.xml && \
rm -f @l_prefix@/etc/apacheds/server.xml.new

