##
##  orbit2.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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

#   package version
%define       V_major   2
%define       V_minor   12
%define       V_level   1

#   package information
Name:         orbit2
Summary:      CORBA Toolkit (v2)
URL:          http://orbit-resource.sourceforge.net/
Vendor:       The GNOME Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        System
License:      GPL
Version:      %{V_major}.%{V_minor}.%{V_level}
Release:      20050205

#   list of sources
Source0:      ftp://ftp.gnome.org/pub/GNOME/sources/ORBit%{V_major}/%{V_major}.%{V_minor}/ORBit%{V_major}-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, glib2, libidl, linc >= 1.1.0, popt, pkgconfig, make, bison, flex, gcc
PreReq:       OpenPKG, openpkg >= 20040130, glib2, libidl, linc >= 1.1.0, popt
AutoReq:      no
AutoReqProv:  no

%description
    ORBit is a CORBA 2.2-compliant Object Request Broker (ORB) featuring
    mature C and Perl bindings. It supports POA, DII, DSI, TypeCode,
    Any, IR and IIOP. Optional features including INS and threading
    are available. ORBit is engineered for the desktop workstation
    environment, with a focus on performance, low resource usage, and
    security.

%track
    prog orbit2 = {
        version   = %{version}
        url       = ftp://ftp.gnome.org/pub/GNOME/sources/ORBit2/
        regex     = (\d+\.\d+(\.\d+)*)\b
        url       = ftp://ftp.gnome.org/pub/GNOME/sources/ORBit2/__NEWVER__/
        regex     = ORBit2-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n ORBit%{V_major}-%{version}
    touch *

%build
    CFLAGS="%{l_cflags -O}"
    case "%{l_platform -t}" in
        *-freebsd* ) CFLAGS="$CFLAGS -pthread" ;;
    esac
    CC="%{l_cc}" \
    CFLAGS="$CFLAGS" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared \
        --disable-nls
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/linc-cleanup-sockets
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/aclocal' \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

