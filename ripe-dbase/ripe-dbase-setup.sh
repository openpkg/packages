#!/bin/sh
##
##  ripedb-setup
##

#   determine MySQL root password
password=`grep "^password" @l_prefix@/etc/mysql/my.pwd |\
          sed -e 's;^password[^=]*= *;;' -e 's; *$;;'`

#   create the MySQL database for RIPE
# FIXME: possible reuse scripts from original distribution
#@l_prefix@/libexec/ripe-dbase/make_db
#@l_prefix@/libexec/ripe-dbase/make_mysql_user
@l_prefix@/bin/mysqladmin --user=root --password=$password create ripe

# FIXME: probably suck RIPE objects vie FTP or their special protocol here
##   create the default RIPE database schema
#@l_prefix@/bin/mysql --user=root --password=$password ripe <@l_prefix@/libexec/ripe-dbase/SQL/create.tables.sql

#   create a MySQL username/password for RIPE
@l_prefix@/bin/mysql --user=root --password=$password mysql <<EOF
GRANT ALL ON ripe.* TO ripe@localhost IDENTIFIED BY 'ripe';
FLUSH PRIVILEGES;
EOF

