#!/bin/sh
./x509-util.sh /openpkg-dev example example example.com "Example Corporation" 3650 1 1 1
( for pem in *.pem; do
      txt=`echo $pem | sed -e 's;\.pem$;.txt;'`
      echo "<file name=\"$pem\">"
      cat $txt $pem
      echo "</file>"
  done
) >x509-example.txt
rm -f example-*.pem
rm -f example-*.txt
