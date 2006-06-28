#!@l_prefix@/lib/openpkg/bash
##
##  build -- OpenPKG Tool Chain "build" command (BOOSTRAP VERSION ONLY)
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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

##
##  This command emulates the "openpkg build openpkg-tools" command
##  in order to bootstrap the installation of the OpenPKG Tool Chain.
##

#   determine OpenPKG distribution URLs (part 1)
url_raw=`$OPENPKG_PREFIX/bin/openpkg release --fmt="%u"`
url_src=""
url_upd=""

#   minimum command line option parsing
while [ $# -gt 0 ]; do
    case "$1" in
        -r  ) shift; url_raw="$1"; shift ;;
        -r* ) url_raw="${1/-r/}";  shift ;;
        *   ) break ;;
    esac
done
case "$url_raw" in
    /* ) url_raw="file://$url_raw" ;;
esac

#   determine OpenPKG distribution URLs (part 2)
case "$url_raw" in
    */SRC ) ;;
    */ ) url_src="${url_raw}SRC";  url_upd="${url_raw}UPD"  ;;
    *  ) url_src="${url_raw}/SRC"; url_upd="${url_raw}/UPD" ;;
esac

#   sanity check usage
if [ $# -eq 1 -a ".$1" = ".openpkg-tools" ]; then
    :
else
    echo "openpkg:ERROR: still not available functionality \"build $*\""                             1>&2
    echo "openpkg:INFO: This functionality is provided by the \"openpkg-tools\" package only!"       1>&2
    echo "openpkg:INFO: Run the command \"$OPENPKG_PREFIX/bin/openpkg build openpkg-tools | sh\" to" 1>&2
    echo "openpkg:INFO: bootstrap the \"openpkg-tools\" package for additional functionality."       1>&2
    echo "openpkg:INFO: This bootstrap version only supports this particular build command."         1>&2
    exit 1
fi

#   determine path to binary RPMs
rpmdir=`$OPENPKG_PREFIX/bin/openpkg rpm --eval '%{_rpmdir}'`

#   iterate through package installation in dependency order
for pkg in openpkg make binutils gcc perl openpkg-tools; do
    #   determine latest package version and URL
    pkg_srpm=""
    pkg_name=""
    for url in $url_upd $url_src $url_raw; do
        if [ ".$url" = . ]; then
            continue
        fi
        pkg_name=`$OPENPKG_PREFIX/lib/openpkg/curl -s "$url/00INDEX.rdf.bz2" |\
            $OPENPKG_PREFIX/lib/openpkg/bzip2 -q -d |\
            egrep "rdf:Description about=\"${pkg}-[0-9]" |\
            sed -e 's;^.*rdf:Description about="\([^"]*\)".*$;\1;' |\
            sed -e "s;^;X;" \
                -e "s;^X${pkg}-\\([0-9][^-]*\\)-\\([^-][^-]*\\);\\2:\\1;" \
                -e "s;^X.*;;" |\
            sort -r | sed -e 'q' |\
            sed -e "s;^\\([^:]*\\):\\(.*\\);${pkg}-\\2-\\1;"`
        if [ ".$pkg_name" != . ]; then
            pkg_srpm="$url/$pkg_name.src.rpm"
            break
        fi
    done
    if [ ".$pkg_name" = . ]; then
        echo "openpkg:ERROR: package \"$pkg\" not found under URLs:" 1>&2
        if [ ".$url_upd" != . ]; then
            echo "openpkg:ERROR: $url_upd" 1>&2
        fi
        if [ ".$url_src" != . ]; then
            echo "openpkg:ERROR: $url_src" 1>&2
        fi
        echo "openpkg:ERROR: $url_raw" 1>&2
        exit 1
    fi

    #   check whether package is already installed
    if [ ".`$OPENPKG_PREFIX/bin/openpkg rpm -q $pkg_name | grep -v 'is not installed'`" != . ]; then
        continue
    fi

    #   determine RPM binary tag
    #   (has to be done _INSIDE_ the loop because of potential
    #   platform changes during bootstrap upgrading!)
    rpmfilename=`$OPENPKG_PREFIX/bin/openpkg rpm --eval '%{_rpmfilename}'`
    rpmtargetcpu=`$OPENPKG_PREFIX/bin/openpkg rpm --eval '%{_target_cpu}'`
    rpmtargetos=`$OPENPKG_PREFIX/bin/openpkg rpm --eval '%{_target_os}'`
    rpmtag=`echo "$rpmfilename" |\
        sed -e 's;^%{NAME}-%{VERSION}-%{RELEASE}\.\(.*\)\.rpm$;\1;' \
            -e "s;%{ARCH};$rpmtargetcpu;" -e "s;%{OS};$rpmtargetos;"`

    #   output build commands
    echo "echo :::: $pkg_srpm ::::"
    if [ ! -f "$rpmdir/$pkg_name.$rpmtag.rpm" ]; then
        echo "$OPENPKG_PREFIX/bin/openpkg rpm --rebuild $pkg_srpm || exit \$?"
    fi
    echo "$OPENPKG_PREFIX/bin/openpkg rpm -Uvh $rpmdir/$pkg_name.$rpmtag.rpm || exit \$?"
    echo "echo :::: $pkg_srpm = \$? ::::"
done

