#!/bin/sh
##
##  Shell-based package for OpenPKG BINARY bootstrap installation
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
##
##  Permission to use, copy, modify, and distribute this software for
##  any purpose with or without fee is hereby granted, provided that
##  the above copyright notice and this permission notice appear in all
##  copies.
##
##  THIS SOFTWARE IS PROVIDED ``AS IS'' AND ANY EXPRESSED OR IMPLIED
##  WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF
##  MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED.
##  IN NO EVENT SHALL THE AUTHORS AND COPYRIGHT HOLDERS AND THEIR
##  CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
##  SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
##  LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF
##  USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
##  ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
##  OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT
##  OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF
##  SUCH DAMAGE.
##

#   defaults
me="$0"
help=0
verbose=0
prefix='@l_prefix@'
susr='@SUSR@'
sgrp='@SGRP@'
musr='@MUSR@'
mgrp='@MGRP@'
rusr='@RUSR@'
rgrp='@RGRP@'
nusr='@NUSR@'
ngrp='@NGRP@'
suid='@SUID@'
sgid='@SGID@'
muid='@MUID@'
mgid='@MGID@'
ruid='@RUID@'
rgid='@RGID@'
nuid='@NUID@'
ngid='@NGID@'

#   establish standard environment
LC_CTYPE=C
export LC_CTYPE
umask 022

#   make sure all essential unpacking tools are available
for tool in sed mkdir dd tar chown chgrp; do
    found=0
    case $tool in
        /* )
            if [ -f $tool ]; then
                found=1
            fi
            ;;
        * )
            for p in `IFS=:; echo $PATH`; do
                if [ -f "$p/$tool" ]; then
                    found=1
                    break
                fi
            done
            ;;
    esac
    if [ $found -eq 0 ]; then
        echo "$me: unable to find tool \"$tool\"" 1>&2
        exit 1
    fi
done

#   parse command line options
for opt
do
    case $opt in
        -*=*) arg=`echo "$opt" | sed 's/^[-_a-zA-Z0-9]*=//'` ;;
           *) arg='' ;;
    esac
    case $opt in
        -h | --help    ) help=1      ;;
        -v | --verbose ) verbose=1   ;;
        --prefix=*     ) prefix=$arg ;;
        *              ) help=1      ;;
    esac
done
if [ ".$prefix" = . ]; then
    help=1
fi
if [ ".$help" = .1 ]; then
    echo "Usage: sh $me [-h|--help] [-v|--verbose] [--prefix=<prefix>]" 2>&1
    exit 1
fi

#   determine current username
cusr=`(id -un) 2>/dev/null ||\
      (id | sed -e 's;^[^(]*(\([^)]*\)).*;\1;') 2>/dev/null ||\
      (whoami) 2>/dev/null ||\
      (who am i | cut "-d " -f1) 2>/dev/null ||\
      echo $LOGNAME`

#   the reason of the following magic you certainly don't want to understand ;)
echo "++ hooking into system environment"
set -- 1
@PRE@

#   make sure prefix/root directory exists
#   and has correct permissions and owner/group
if [ ! -d $prefix ]; then
    #   create prefix/root directory from scratch
    echo "++ creating OpenPKG instance root $prefix"
    d=''
    for c in `IFS=/; echo $prefix`; do
        d="$d/$c"
        if [ ! -d $d ]; then
            mkdir $d || exit 1
            chmod 755 $d || exit 1
            if [ ".$cusr" = .root ]; then
                chown $musr $d >/dev/null 2>&1 || true
                chgrp $mgrp $d >/dev/null 2>&1 || true
            fi
        fi
    done
else
    #   adjust already existing prefix/root directory
    echo "++ fixating OpenPKG instance root $prefix"
    chmod 755 $prefix || exit 1
    if [ ".$cusr" = .root ]; then
        chown $musr $prefix >/dev/null 2>&1 || true
        chgrp $mgrp $prefix >/dev/null 2>&1 || true
    fi
fi

#   extract and install binary distribution files
echo "++ extracting binary distribution"
dd if=$me bs=8192 skip=8 2>/dev/null |\
    (cd $prefix; tar x${v}f - 2>/dev/null)
echo "++ installing binary distribution"
( cd $prefix || exit 1
  ./openpkg.bzip2 -d -c openpkg.tar.bz2 | ./openpkg.tar x${v}f - 2>/dev/null
  rm -f openpkg.tar openpkg.bzip2 openpkg.tar.bz2 >/dev/null 2>&1 || true
) || exit 1

#   fixate installation files
echo "++ fixating OpenPKG installation files"
( echo 'fixate () {'
  echo '    chmod "$1" "$4"'
  echo '    chown "$2" "$4"'
  echo '    chgrp "$3" "$4"'
  echo '}'
  $prefix/bin/rpm -qa \
      --qf '[fixate %7.7{FILEMODES:octal} %{FILEUSERNAME:shescape} %{FILEGROUPNAME:shescape} ::%{FILENAMES:shescape}\n]' |\
      grep -v '(none)' | sed 's/^fixate .../fixate /' | sed -e "s; ::\\(.\\)@l_prefix@; \\1$prefix;"
) | sh 2>/dev/null || true

#   die explicitly just before the shell would discover
#   that we carry mega-bytes of data with us... ;-)
exit 0

#   the distribution tarball is appended in raw format directly to the
#   end of this script, just leaded by padding whitespaces which make
#   sure that the tarball data starts at the pre-defined offset of 64KB.
#   This allows us to unpack the tarball by just skipping the leading
#   64KB (= 8192*8, see above).

