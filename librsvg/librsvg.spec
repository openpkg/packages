##
##  librsvg.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_major   2.8
%define       V_minor   1

#   package information
Name:         librsvg
Summary:      Scalable Vector Graphics (SVG) Library
URL:          http://librsvg.sourceforge.net/
Vendor:       The GNOME Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Graphics
License:      LGPL
Version:      %{V_major}.%{V_minor}
Release:      20041001

#   list of sources
Source0:      http://fgo-temp.acc.umu.se/pub/gnome/sources/librsvg/%{V_major}/librsvg-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libxml, libart, glib2, gtk2, pango, popt
PreReq:       libxml, libart, glib2, gtk2, pango, popt
AutoReq:      no
AutoReqProv:  no

%description
    LibRSVG is a rendering library for Scalable Vector Graphics (SVG).

%track
    prog librsvg = {
        version   = %{version}
        url       = ftp://ftp.gnome.org/pub/GNOME/sources/librsvg/
        regex     = (\d+\.\d+)
        url       = ftp://ftp.gnome.org/pub/GNOME/sources/librsvg/__NEWVER__/
        regex     = librsvg-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;^\(SUBDIRS =.*\) moz-plugin\(.*\)$;\1\2;' \
        Makefile.in

%build
    ( echo "ac_cv_path_MOZILLA_CONFIG=no"
    ) >config.cache
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/mozilla
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

