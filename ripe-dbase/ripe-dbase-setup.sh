#!/bin/sh
##
##  ripedb-setup
##

#   determine MySQL root password
password=`grep "^password" @l_prefix@/etc/mysql/my.pwd |\
          sed -e 's;^password[^=]*= *;;' -e 's; *$;;'`

# FIXME: Not sure about the database name here, because after all the
#        'RIPADMIN' is created below by create.RIPADMIN.sql. The
#        'create.tables.sql' should come first however, as is done in
#        example scripts in the vendor sources. It gets passed a variable
#        'DB' which is very unclear. I guess I'll put 'RIPADMIN' in there,
#        though that is very suspicious becuase 'RIPADMIN' is possibly not
#        created yet (see first sentence in this FIXME).
@l_prefix@/bin/mysqladmin --user=root --password=$password create RIPADMIN

#   create the default RIPE database schema
# FIXME: Do we need all of this SQL code, and what is the meaning of one
#        pass or two pass database creation? Which do we want to do?
@l_prefix@/bin/mysql --user=root --password=$password RIPADMIN <@l_prefix@/libexec/ripe-dbase/SQL/create.tables.sql
@l_prefix@/bin/mysql --user=root --password=$password <@l_prefix@/libexec/ripe-dbase/SQL/create.RIPADMIN.sql
@l_prefix@/bin/mysql --user=root --password=$password RIPADMIN <@l_prefix@/libexec/ripe-dbase/SQL/main.index.1
@l_prefix@/bin/mysql --user=root --password=$password RIPADMIN <@l_prefix@/libexec/ripe-dbase/SQL/aux.index.2
@l_prefix@/bin/mysql --user=root --password=$password RIPADMIN <@l_prefix@/libexec/ripe-dbase/SQL/leaf.index.2

# FIXME: Probably suck RIPE objects vie FTP or their special protocol here

#   create a MySQL username/password for RIPE
# FIXME: Is this the database name that we should use for the first FIXME?
@l_prefix@/bin/mysql --user=root --password=$password mysql <<EOF
GRANT ALL ON RIPADMIN.* TO ripe@localhost IDENTIFIED BY 'RIPADMIN';
FLUSH PRIVILEGES;
EOF

