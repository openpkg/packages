##
##  gconf.spec -- OpenPKG RPM Package Specification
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
%define       V_major 2.18
%define       V_minor 0.1

#   package information
Name:         gconf
Summary:      GNOME Configuration/Preference Facility
URL:          http://www.gnome.org/projects/gconf/
Vendor:       The GNOME Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Database
License:      GPL
Version:      %{V_major}.%{V_minor}
Release:      20070306

#   list of sources
Source0:      ftp://ftp.gnome.org/pub/GNOME/sources/GConf/%{V_major}/GConf-%{version}.tar.bz2
Patch0:       gconf.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, pkgconfig, gcc, perl, perl-xml
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  glib2, orbit2, libxml, gettext
PreReq:       glib2, orbit2, libxml, gettext
AutoReq:      no
AutoReqProv:  no

%description
    GConf is a system for storing application preferences. It is
    intended for user preferences, not for general configuration files
    or for arbitrary data storage.

%track
    prog gconf = {
        version   = %{version}
        url       = ftp://ftp.gnome.org/pub/GNOME/sources/GConf/
        regex     = (\d+\.\d+)
        url       = ftp://ftp.gnome.org/pub/GNOME/sources/GConf/__NEWVER__/
        regex     = GConf-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n GConf-%{version}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lintl" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --disable-gtk \
        --enable-shared
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/gconf
    mv  $RPM_BUILD_ROOT%{l_prefix}/share/sgml/gconf/gconf-1.0.dtd \
        $RPM_BUILD_ROOT%{l_prefix}/share/gconf/
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/sgml
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gtk-doc
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/GConf/2/lib*.la
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/GConf/2/lib*.a
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/lib*.s[ol]*
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/aclocal' \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

