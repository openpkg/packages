##
##  ctalk.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   package versions
%define       V_opkg  0.0.96a.20100212
%define       V_ctalk 0.0.96a-20100212
%define       V_ctpp  1.0.55

#   package information
Name:         ctalk
Summary:      Object-Orientation Extensions for ISO-C
URL:          http://www.ctalklang.org/
Vendor:       Robert Kiesling
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      GPL
Version:      %{V_opkg}
Release:      20100212

#   list of sources
Source0:      http://www.ctalklang.org/files/ctalk-%{V_ctalk}.tar.gz
Source1:      http://www.ctalklang.org/files/ctpp-%{V_ctpp}.tar.gz
Patch0:       ctalk.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    Ctalk adds object oriented programming features, including an object
    class hierarchy, methods, and operator overloading, to ANSI and ISO
    C source code. It also contains the C99 compliant C preprocessor
    ctpp(1) which can be used stand-alone, too.

%track
    prog ctalk = {
        version   = %{V_ctalk}
        url       = http://www.ctalklang.org/files/index.php
        regex     = ctalk-(__VER__)\.tar\.gz
    }
    prog ctalk:ctpp = {
        version   = %{V_ctpp}
        url       = http://www.ctalklang.org/files/index.php
        regex     = ctpp-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %patch -p0
    for dir in ctpp-* ctalk-*; do
        ( echo "#!/bin/sh"
          echo "%{l_shtool} install \${1+\"\$@\"}"
        ) >$dir/install-sh
        chmod a+x $dir/install-sh
    done

%build
    ( cd ctalk-*
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="-DWITHOUT_X11" \
      ./configure \
          --prefix=%{l_prefix} \
          --mandir=%{l_prefix}/man \
          --infodir=%{l_prefix}/info \
          --without-x \
          --disable-shared
      %{l_make} %{l_mflags}
    ) || exit $?
    ( cd ctpp-*
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ./configure \
          --prefix=%{l_prefix} \
          --mandir=%{l_prefix}/man \
          --infodir=%{l_prefix}/info \
          --disable-shared
      %{l_make} %{l_mflags}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd ctalk-*
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    ( cd ctpp-*
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

