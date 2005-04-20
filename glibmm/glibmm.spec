##
##  glibmm.spec -- OpenPKG RPM Specification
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

#   FIXME: msvb: still needs renaming of versioned libs

#   package version
%define       V_glibmm         2.6.1
%define       V_glibmm_major   2.6

#   package information
Name:         glibmm
Summary:      C++ interface for glib
URL:          http://www.gtkmm.org/
Vendor:       Daniel Elstner
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Algorithm
License:      LGPL
Version:      %{V_glibmm}
Release:      20050420

#   list of sources
Source0:      http://ftp.gnome.org/pub/GNOME/sources/glibmm/%{V_glibmm_major}/glibmm-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, libsigcxx, glib2, gcc
PreReq:       OpenPKG, openpkg >= 20040130, libsigcxx, glib2
AutoReq:      no
AutoReqProv:  no

%description
    glibmm provides C++ header files and libraries for use in programming
    with glib in a standard C++ development environment.

%track
    prog glibmm = {
        version   = %{version}
        url       = http://ftp.gnome.org/pub/GNOME/sources/glibmm/%{V_glibmm_major}/
        regex     = glibmm-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;\(PKG_CONFIG.*--libs\);\1 --static;' \
        configure

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/glibmm \
        --sysconfdir=%{l_prefix}/etc/glibmm \
        --localstatedir=%{l_prefix}/var/glibmm \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    mv $RPM_BUILD_ROOT%{l_prefix}/include/glibmm-*/* \
        $RPM_BUILD_ROOT%{l_prefix}/include
    mv $RPM_BUILD_ROOT%{l_prefix}/lib/glibmm-*/include/glibmmconfig.h \
        $RPM_BUILD_ROOT%{l_prefix}/include
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/glibmm-*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/glibmm-*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

