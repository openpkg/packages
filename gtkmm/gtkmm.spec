##
##  gtkmm.spec -- OpenPKG RPM Package Specification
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
%define       V_gtkmm        2.10.10
%define       V_gtkmm_major  2.10

#   package information
Name:         gtkmm
Summary:      C++ interface for GTK
URL:          http://www.gtkmm.org/
Vendor:       Daniel Elstner
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        XWindow
License:      LGPL
Version:      %{V_gtkmm}
Release:      20070502

#   list of sources
Source0:      http://ftp.gnome.org/pub/GNOME/sources/gtkmm/%{V_gtkmm_major}/gtkmm-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, gcc::with_cxx = yes, pkgconfig
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  gtk2, glibmm >= 2.12.9, cairomm >= 1.2
PreReq:       gtk2, glibmm >= 2.12.9, cairomm >= 1.2
AutoReq:      no
AutoReqProv:  no

%description
    GTKmm is the official C++ API for the popular GUI library GTK+.
    Highlights include typesafe callbacks, widgets extensible via
    inheritance and a comprehensive set of widgets. The programmer can
    create user interfaces either in code or with Glade.

%track
    prog gtkmm = {
        version   = %{version}
        url       = http://ftp.gnome.org/pub/GNOME/sources/gtkmm/%{V_gtkmm_major}/
        regex     = gtkmm-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;^\(SUBDIRS.*\)demos *;\1;g' \
        -e 's;^\(SUBDIRS.*\)docs *;\1;g' \
        -e 's;^\(SUBDIRS.*\)examples *;\1;g' \
        -e 's;^\(SUBDIRS.*\)tests *;\1;g' \
        Makefile.in

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/gtkmm \
        --sysconfdir=%{l_prefix}/etc/gtkmm \
        --localstatedir=%{l_prefix}/var/gtkmm \
        --disable-examples \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    mv $RPM_BUILD_ROOT%{l_prefix}/include/atkmm-*/* \
        $RPM_BUILD_ROOT%{l_prefix}/include
    mv $RPM_BUILD_ROOT%{l_prefix}/include/gdkmm-*/* \
        $RPM_BUILD_ROOT%{l_prefix}/include
    mv $RPM_BUILD_ROOT%{l_prefix}/include/gtkmm-*/* \
        $RPM_BUILD_ROOT%{l_prefix}/include
    mv $RPM_BUILD_ROOT%{l_prefix}/include/pangomm-*/* \
        $RPM_BUILD_ROOT%{l_prefix}/include
    mv $RPM_BUILD_ROOT%{l_prefix}/lib/gdkmm-*/include/gdkmmconfig.h \
        $RPM_BUILD_ROOT%{l_prefix}/include
    mv $RPM_BUILD_ROOT%{l_prefix}/lib/gtkmm-*/include/gtkmmconfig.h \
        $RPM_BUILD_ROOT%{l_prefix}/include
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/atkmm-*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/gdkmm-*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/gtkmm-*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/pangomm-*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/gtkmm-*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/gdkmm-*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gtkmm/devhelp
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gtkmm/doc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

