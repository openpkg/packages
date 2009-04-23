##
##  dash.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_base     0.5.5.1
%define       V_revision 2

#   package information
Name:         dash
Summary:      Debian Almquist Shell
URL:          http://packages.debian.org/etch/dash
Vendor:       Kenneth Almquist et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Shell
License:      BSD
Version:      %{V_base}.%{V_revision}
Release:      20090423

#   package options
%option       with_libedit  no

#   list of sources
Source0:      http://ftp.de.debian.org/debian/pool/main/d/dash/dash_%{V_base}.orig.tar.gz
Patch0:       http://ftp.de.debian.org/debian/pool/main/d/dash/dash_%{V_base}-%{V_revision}.diff.gz
Patch1:       dash.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
%if "%{with_libedit}" == "yes"
BuildPreReq:  libedit, pkgconfig
PreReq:       libedit
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Debian Almquist Shell (DASH) is a very small footprint and POSIX
    compliant Bourne-Shell. It is /bin/sh on Debian and Ubuntu.

%track
    prog dash = {
        version   = %{version}
        url       = http://ftp.de.debian.org/debian/pool/main/d/dash/
        regex     = dash_(__VER__)\.orig\.tar\.gz
    }

%prep
    %setup -q -n dash-%{V_base}
    %patch -p0 -P 0 1

%build
    export CC="%{l_cc}"
    export CFLAGS="%{l_cflags -O}"
    export CPPFLAGS="%{l_cppflags}"
    export LDFLAGS="%{l_ldflags}"
    export LIBS=""
%if "%{with_libedit}" == "yes"
    CFLAGS="$CFLAGS `pkg-config libedit --cflags-only-other`" \
    CPPFLAGS="$CPPFLAGS `pkg-config libedit --cflags-only-I`" \
    LDFLAGS="$LDFLAGS `pkg-config libedit --libs-only-L`" \
    LIBS="$LIBS `pkg-config libedit --libs-only-l`" \
%endif
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
%if "%{with_libedit}" == "yes"
        --with-libedit
%else
        --without-libedit
%endif
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

