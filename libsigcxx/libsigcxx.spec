##
##  libsigcxx.spec -- OpenPKG RPM Specification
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

#   FIXME MSvB: Still needs renaming of versioned libs

#   package version
%define       V_libsigcxx        2.0.10
%define       V_libsigcxx_major  2.0

#   package information
Name:         libsigcxx
Summary:      Callback Framework Library
URL:          http://libsigc.sourceforge.net/
Vendor:       Karl Nelson
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Development
License:      LGPL
Version:      %{V_libsigcxx}
Release:      20050309

#   list of sources
Source0:      ftp://ftp.gnome.org/pub/GNOME/sources/libsigc++/%{V_libsigcxx_major}/libsigc++-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    libsigc++ implements a typesafe callback system for standard C++. It
    allows the programmer to define signals and to connect those signals
    to any member or global callback function, regardless of whether it
    is static or virtual. It also contains adaptor classes for connection
    of dissimilar callbacks and is easier to use than most other C++
    callback libraries.

%track
    prog libsigcxx = {
        version   = %{version}
        url       = ftp://ftp.gnome.org/pub/GNOME/sources/libsigc++/%{V_libsigcxx_major}/
        regex     = libsigc\+\+-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n libsigc++-%{version}

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/libsigcxx \
        --sysconfdir=%{l_prefix}/etc/libsigcxx \
        --localstatedir=%{l_prefix}/var/libsigcxx \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/*/sigc++/macros
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/*/sigc++/adaptors/macros
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/*/sigc++/adaptors/lambda/macros
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/*/sigc++/functors/macros
    mv $RPM_BUILD_ROOT%{l_prefix}/include/*/sigc++ \
        $RPM_BUILD_ROOT%{l_prefix}/include
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/sigc++-*
    mv $RPM_BUILD_ROOT%{l_prefix}/lib/sigc++-2.0/include/* \
        $RPM_BUILD_ROOT%{l_prefix}/include
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/sigc++-2.0
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

