#!/bin/sh

ROOTFILE=./db.root

date=`date '+%Y-%m-%d'`
cat >$ROOTFILE <<EOT
;;
;;  db.root -- Internet Root Nameservers
;;  DO NOT EDIT, IT WAS AUTOMATICALLY CREATED ON $date BY db.root.sh!
;;

EOT
for i in A B C D E F G H I J K L M; do
    @l_prefix@/bin/dig @$i.ROOT-SERVERS.NET . NS >$ROOTFILE.raw && break
done
[ -f $ROOTFILE.raw ] || exit 1
awk <$ROOTFILE.raw '
  /IN[ 	]NS/ { printf("%-20s 99999999  IN  NS  %s\n", $1, $NF); }
  /IN[ 	]A/  { printf("%-20s 99999999  IN  A   %s\n", $1, $NF); }
' |\
egrep -v '^;' |\
sort >>$ROOTFILE
echo "" >>$ROOTFILE
rm $ROOTFILE.raw

