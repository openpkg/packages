#!/bin/sh
##
##  dex-setup.sh -- Roundcube RDBMS Setup Utility
##

#   command line argument sanity check
prg="$0"
if [ $# -eq 0 ]; then
    echo "$prg:ERROR: invalid command line" 1>&2
    echo "$prg:USAGE: $prg install [<database-directory>]" 1>&2
    echo "$prg:USAGE: $prg uninstall" 1>&2
    exit 1
fi

#   database configuration
db_dir="@l_prefix@/var/dex/db"
db_name="dex"
db_user="dex"
db_pass="dex"

#   determine RDBMS-specific details
db_sname=`grep "^superuser_database" @l_prefix@/var/postgresql/db/pg_superuser.conf |\
          sed -e 's;^ *superuser_database="\(.*\)".*;\1;'`
db_suser=`grep "^superuser_username" @l_prefix@/var/postgresql/db/pg_superuser.conf |\
          sed -e 's;^ *superuser_username="\(.*\)".*;\1;'`
db_spass=`grep "^superuser_password" @l_prefix@/var/postgresql/db/pg_superuser.conf |\
          sed -e 's;^ *superuser_password="\(.*\)".*;\1;'`

#   dispatch operation
cmd="${1:-"install"}"
shift
case "$cmd" in
    install )
        ##
        ##  create the database
        ##
        if [ $# -gt 0 ]; then
            db_dir="$1"
            shift
        fi
        ( echo "CREATE ROLE $db_user LOGIN ENCRYPTED PASSWORD '$db_pass' NOCREATEDB NOCREATEROLE;"
          echo "CREATE TABLESPACE $db_name OWNER $db_user LOCATION '$db_dir';"
          echo "CREATE DATABASE $db_name WITH ENCODING 'UTF8' TEMPLATE template0 OWNER $db_user TABLESPACE $db_name;"
          echo "GRANT ALL PRIVILEGES ON DATABASE $db_name TO $db_user;"
        ) | PGPASSWORD="$db_spass" @l_prefix@/bin/psql -q -U "$db_suser" -d "$db_sname" -f-

        ##
        ##  update configuration
        ##
        secret1="`dd if=/dev/random bs=1 count=32  2>/dev/null | @l_prefix@/bin/openssl base64 | tr -d '\n'`"
        secret2="`dd if=/dev/random bs=1 count=128 2>/dev/null | @l_prefix@/bin/openssl base64 | tr -d '\n'`"
        cp -p @l_prefix@/etc/dex/dex-config.sh @l_prefix@/etc/dex/dex-config.sh.orig
        sed -e "s;@DEX_COMMON_KEY_SECRETS@;$secret1;" \
            -e "s;@DEX_OVERLORD_ADMIN_API_SECRET@;$secret2;" \
            <@l_prefix@/etc/dex/dex-config.sh.orig \
            >@l_prefix@/etc/dex/dex-config.sh
        rm -f @l_prefix@/etc/dex/dex-config.sh.orig
        ;;

    uninstall )
        ##
        ##  remove the database
        ##
        ( echo "DROP DATABASE $db_name;"
          echo "DROP TABLESPACE $db_name;"
          echo "DROP ROLE $db_user;"
        ) | PGPASSWORD="$db_spass" @l_prefix@/bin/psql -q -U "$db_suser" -d "$db_sname" -f-
        ;;
esac

