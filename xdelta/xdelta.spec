##
##  xdelta.spec -- OpenPKG RPM Package Specification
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
%define       V_v1   1.1.3
%define       V_v3   30f

#   package information
Name:         xdelta
Summary:      Binary Difference Tool
URL:          http://xdelta.sourceforge.net/
Vendor:       Joshua P. MacDonald
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Patching
License:      GPL
Version:      %{V_v1}
Release:      20070611

#   package options
%option       with_v3  no

#   list of sources
Source0:      http://switch.dl.sourceforge.net/xdelta/xdelta-%{V_v1}.tar.gz
Source1:      http://switch.dl.sourceforge.net/xdelta/xdelta%{V_v3}.tar.gz
Patch0:       xdelta.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, glib, zlib, gcc, config
PreReq:       OpenPKG, openpkg >= 20040130, glib, zlib
AutoReq:      no
AutoReqProv:  no

%description
    Xdelta is a complete system for managing delta-compressed storage
    and network transport. Using the Xdelta system, you can easily
    incorporate this functionality into your application.

%track
    prog xdelta = {
        version   = %{V_v1}
        url       = http://prdownloads.sourceforge.net/xdelta/
        regex     = xdelta-(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog xdelta:v3 = {
        version   = %{V_v3}
        url       = http://prdownloads.sourceforge.net/xdelta/
        regex     = xdelta(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %patch -p0 -d xdelta-%{V_v1}
    %{l_prefix}/bin/config install xdelta-%{V_v1}/
%if "%{with_v3}" == "yes"
    %setup -q -D -T -a 1
%endif

%build
    ( cd xdelta-%{V_v1}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O} %{l_cppflags}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --disable-shared
      %{l_make} %{l_mflags -O}
    ) || exit $?
%if "%{with_v3}" == "yes"
    ( cd xdelta%{V_v3}
      %{l_shtool} subst \
          -e 's;ulong;unsigned long;g' \
          -e 's;EBADR;EBADF;g' \
          -e 's;trunc;my_trunc;g' \
          *.[ch]
      %{l_shtool} subst \
          -e 's;gcc;%{l_cc};g' \
          Makefile
      %{l_make} %{l_mflags} xdelta3-everything xdelta3-all.o
      ar cr libxdelta3.a xdelta3-all.o
      ranlib libxdelta3.a
    ) || exit $?
%endif

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd xdelta-%{V_v1}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
%if "%{with_v3}" == "yes"
    ( cd xdelta%{V_v3}
      %{l_shtool} mkdir -f -p -m 755 \
          $RPM_BUILD_ROOT%{l_prefix}/bin \
          $RPM_BUILD_ROOT%{l_prefix}/include \
          $RPM_BUILD_ROOT%{l_prefix}/lib
      %{l_shtool} install -c -s -m 755 \
          xdelta3-everything $RPM_BUILD_ROOT%{l_prefix}/bin/xdelta3
      %{l_shtool} install -c -m 644 \
          libxdelta3.a $RPM_BUILD_ROOT%{l_prefix}/lib/
      %{l_shtool} install -c -m 644 \
          xdelta3.h $RPM_BUILD_ROOT%{l_prefix}/include/
    ) || exit $?
%endif
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

