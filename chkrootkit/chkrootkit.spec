##
##  chkrootkit.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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

#   package information
Name:         chkrootkit
Summary:      Check for Rootkits
URL:          http://www.chkrootkit.org/
Vendor:       Nelson Murilo
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        System
License:      GPL
Version:      0.44
Release:      20040902

#   list of sources
Source0:      ftp://ftp.pangeia.com.br/pub/seg/pac/chkrootkit-%{version}.tar.gz
Patch0:       chkrootkit.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    The chkrootkit is a tool to locally check for signs of a rootkit.
    It checks system binaries for rootkit modification, checks if the
    interface is in promiscuous mode, checks for lastlog, wtmp, and
    wtmpx deletions, checks for signs of LKM trojans, and performs
    quick and dirty strings replacement.

%track
    prog chkrootkit = {
        version   = %{version}
        url       = ftp://ftp.pangeia.com.br/pub/seg/pac/
        regex     = chkrootkit-(\d+\.\d+[^a]?)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}"
    CFLAGS="%{l_cflags -O} -DHAVE_LASTLOG_H"
    STATIC=""
    LDFLAGS="%{l_ldflags}"
    LIBS=""
    case "%{l_platform -t}" in
        *-sunos* )
            CFLAGS="$CFLAGS -DSOLARIS2"
            STATIC="-B static"
            LIBS="$LIBS -lsocket -ldl"
            ;;
    esac
    %{l_make} %{l_mflags} \
        CC=$CC \
        CFLAGS="$CFLAGS" \
        STATIC="$STATIC" \
        LDFLAGS="$LDFLAGS" \
        LIBS="$LIBS"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/chkrootkit
    %{l_shtool} install -c -m 755 \
        check_wtmpx chkdirs chklastlog chkproc \
        chkrootkit chkwtmp ifpromisc strings-static \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/chkrootkit/
    strip $RPM_BUILD_ROOT%{l_prefix}/libexec/chkrootkit/* >/dev/null 2>&1 || true
    ( echo "#!/bin/sh"
      echo "cd %{l_prefix}/libexec/chkrootkit"
      echo "exec ./chkrootkit \${1+\"$@\"}"
    ) >$RPM_BUILD_ROOT%{l_prefix}/bin/chkrootkit
    chmod 755 $RPM_BUILD_ROOT%{l_prefix}/bin/chkrootkit
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

