##
##  xterm.spec -- OpenPKG RPM Specification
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

#   package versions
%define       V_xterm        196
%define       V_xtermset     0.5.2
%define       V_xtermcontrol 2.7

#   package information
Name:         xterm
Summary:      Terminal Emulation for X11
URL:          http://invisible-island.net/xterm/
Vendor:       X Consortium, Thomas E. Dickey
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        XWindow
License:      X11
Version:      %{V_xterm}
Release:      20050111

#   list of sources
Source0:      ftp://invisible-island.net/xterm/xterm-%{V_xterm}.tgz
Source1:      http://osdn.dl.sourceforge.net/sourceforge/clts/xtermset-%{V_xtermset}.tar.gz
Source2:      http://www.thrysoee.dk/xtermcontrol/xtermcontrol-%{V_xtermcontrol}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, xaw3d
PreReq:       OpenPKG, openpkg >= 20040130, X11, xaw3d
AutoReq:      no
AutoReqProv:  no

%description
    Xterm is a terminal emulator for the X Window System. It provides
    DEC VT102 compatible terminals for programs that cannot use the
    window system directly. This version implements ISO/ANSI colors
    using the "new" color model (i.e., background color erase). It also
    implements most of the control sequences for VT220.

%track
    prog xterm = {
        comment   = "rse: xterm 197 is broken: segfaults under at least FreeBSD 5.3"
        version   = %{V_xterm}
        url       = ftp://dickey.his.com/xterm/
        regex     = xterm-(__VER__)\.tgz
    }
    prog xterm:xtermcontrol = {
        version   = %{V_xtermcontrol}
        url       = http://www.thrysoee.dk/xtermcontrol/
        regex     = xtermcontrol-(__VER__)\.tar\.gz
    }
    prog xterm:xtermset = {
        version   = %{V_xtermset}
        url       = http://prdownloads.sourceforge.net/clts/
        regex     = xtermset-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %{l_shtool} subst \
        -e 's;/usr/contrib/X11R6;%{l_prefix};g' \
        xterm-%{V_xterm}/configure
    %{l_shtool} subst \
        -e 's;\(ACLOCAL\)=.*;\1=true;g' \
        -e 's;\(AUTOCONF\)=.*;\1=true;g' \
        -e 's;\(AUTOMAKE\)=.*;\1=true;g' \
        -e 's;\(AUTOHEADER\)=.*;\1=true;g' \
        -e 's;\(MAKEINFO\)=.*;\1=true;g' \
        xtermset-%{V_xtermset}/configure

%build
    ( cd xterm-%{V_xterm}
      case "%{l_platform -t}" in
          *-sunos* )
              echo "ac_cv_func_XkbBell=no" >config.cache
              ;;
      esac
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ./configure \
          --cache-file=./config.cache \
          --prefix=%{l_prefix} \
          --with-x \
          --x-includes=`%{l_rc} --query x11_incdir` \
          --x-libraries=`%{l_rc} --query x11_libdir` \
          --with-Xaw3d \
          --disable-tek4014 \
          --disable-vt52 \
          --disable-active-icon \
          --disable-i18n
      %{l_make} %{l_mflags -O}
    ) || exit $?
    ( cd xtermset-%{V_xtermset}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ./configure \
          --cache-file=./config.cache \
          --prefix=%{l_prefix}
      %{l_make} %{l_mflags -O}
    ) || exit $?
    ( cd xtermcontrol-%{V_xtermcontrol}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ./configure \
          --prefix=%{l_prefix}
      %{l_make} %{l_mflags -O}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd xterm-%{V_xterm}
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?
    ( cd xtermset-%{V_xtermset}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    ( cd xtermcontrol-%{V_xtermcontrol}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/aclocal
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(4755,%{l_susr},%{l_mgrp}) %{l_prefix}/bin/xterm'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

