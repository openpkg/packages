##
##  gnet.spec -- OpenPKG RPM Specification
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
Name:         gnet
Summary:      Networking Library
URL:          http://www.gnetlibrary.org/
Vendor:       David Helder
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      LGPL
Version:      2.0.5
Release:      20040302

#   package options
%option       with_threads no

#   list of sources
Source0:      http://www.gnetlibrary.org/src/gnet-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, glib
PreReq:       OpenPKG, openpkg >= 20040130, glib
%if "%{with_threads}" == "yes"
BuildPreReq:  glib::with_threads = yes
PreReq:       glib::with_threads = yes
%else
BuildPreReq:  glib::with_threads = no
PreReq:       glib::with_threads = no
%endif
AutoReq:      no
AutoReqProv:  no

%description
    GNet is a simple network library. It is written in C,
    object-oriented, and built upon GLib. It is intended to be small,
    fast, easy-to-use, and easy to port.

%track
    prog gnet = {
        version   = %{version}
        url       = http://www.gnetlibrary.org/src/
        regex     = gnet-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e '/gtkdoc-fixxref/d' \
        -e '/mv/s; \(\$(HTML_DIR)\) *$; $(DESTDIR)\1;' \
        doc/Makefile.in

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-pthreads \
%if "%{with_threads}" != "yes"
        --enable-threadsafe-gethostbyname \
        --enable-threadsafe-getaddrinfo \
%endif
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/aclocal'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

