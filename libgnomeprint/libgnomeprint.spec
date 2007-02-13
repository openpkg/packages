##
##  libgnomeprint.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_major 2.17
%define       V_minor 91

#   package information
Name:         libgnomeprint
Summary:      GNOME Printing Engine
URL:          http://www.gnome.org/projects/gnome-print/
Vendor:       The GNOME Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Typesetting
License:      GPL
Version:      %{V_major}.%{V_minor}
Release:      20070213

#   list of sources
Source0:      http://ftp.gnome.org/pub/gnome/sources/libgnomeprint/%{V_major}/libgnomeprint-%{version}.tar.gz
Patch0:       libgnomeprint.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, pkgconfig, perl, perl-xml
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libiconv, gettext, glib2, pango, freetype, fontconfig, zlib, libart, libxml
PreReq:       libiconv, gettext, glib2, pango, freetype, fontconfig, zlib, libart, libxml
AutoReq:      no
AutoReqProv:  no

%description
    libgnomeprint is a C API that implements the Postscript imaging
    model. It is part of the GNOME toolkit. It currently contains
    Postscript, PDF, on-screen preview, Metafile and a Generic bitmap
    driver.

%track
    prog libgnomeprint = {
        version   = %{version}
        url       = http://ftp.gnome.org/pub/gnome/sources/libgnomeprint/
        regex     = (\d+\.\d+(\.\d+)*)/
        url       = http://ftp.gnome.org/pub/gnome/sources/libgnomeprint/__NEWVER__/
        regex     = libgnomeprint-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --without-papi \
        --without-cups
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gtk-doc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/lib/libgnomeprint/modules/*.a
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/lib/libgnomeprint/modules/*/*.a
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/lib/libgnomeprint*.so*
    %{l_shtool} subst \
        -e 's;^\(dlname=.\).*\(.\)$;\1\2;' \
        -e 's;^\(library_names=.\).*\(.\)$;\1\2;' \
        $RPM_BUILD_ROOT%{l_prefix}/lib/libgnomeprint-*.la
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

