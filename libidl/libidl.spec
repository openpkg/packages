##
##  libidl.spec -- OpenPKG RPM Specification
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
%define       V_major 0.8
%define       V_minor 5

#   package information
Name:         libidl
Summary:      CORBA Interface Definition Language (IDL) Library
URL:          http://www.libidl.org/
Vendor:       Andrew T. Veliath
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        System
License:      LGPL
Version:      %{V_major}.%{V_minor}
Release:      20050210

#   list of sources
Source0:      ftp://ftp.gnome.org/pub/GNOME/sources/libIDL/%{V_major}/libIDL-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, glib2 >= 2.2.0, pkgconfig, flex, bison
PreReq:       OpenPKG, openpkg >= 20040130, glib2 >= 2.2.0
AutoReq:      no
AutoReqProv:  no

%description
    libIDL is a library for creating trees of CORBA Interface Definition
    Language (IDL) files, which is a specification for defining portable
    interfaces.

%track
    prog libidl = {
        version   = %{version}
        url       = ftp://ftp.gnome.org/pub/GNOME/sources/libIDL/
        regex     = (\d+\.\d+(\.\d+)*)\b
        url       = ftp://ftp.gnome.org/pub/GNOME/sources/libIDL/__NEWVER__/
        regex     = libIDL-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n libIDL-%{version}
    %{l_shtool} subst \
        -e 's;/libIDL-2\.0\([^.]\);/libIDL\1;g' \
        -e 's;libIDL-2\.la;libIDL2.la;g' \
        -e 's;-lIDL-2;-lIDL2;g' \
        Makefile.in libIDL-config-2.in libIDL-2.0.pc.in
    %{l_shtool} subst \
        -e 's;^\(libIDLincludedir.*=.*libIDL\)-2.0/libIDL;\1;' \
        include/libIDL/Makefile.in

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/*.la
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/aclocal' \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

