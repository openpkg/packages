##
##  xrender.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_render  0.8
%define       V_xrender 0.8.4

#   package information
Name:         xrender
Summary:      X11 Render Extension Library
URL:          http://fontconfig.org/
Vendor:       Freedesktop Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        XWindow
License:      GPL
Version:      %{V_xrender}
Release:      20061013

#   list of sources
Source0:      http://freedesktop.org/~ajax/xlibs-release/renderext-%{V_render}.tar.bz2
Source1:      http://freedesktop.org/~ajax/xlibs-release/libXrender-%{V_xrender}.tar.bz2
Patch0:       xrender.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, pkgconfig
PreReq:       OpenPKG, openpkg >= 20040130, X11
AutoReq:      no
AutoReqProv:  no

%description
    Xrender is an X-Windows extension library for rendering objects.

%track
    prog xrender:renderext = {
        version   = %{V_render}
        url       = http://freedesktop.org/~ajax/xlibs-release/
        regex     = \brenderext-(__VER__)\.tar\.(gz|bz2)
    }
    prog xrender:xrender = {
        version   = %{V_xrender}
        url       = http://freedesktop.org/~ajax/xlibs-release/
        regex     = libXrender-(__VER__)\.tar\.(gz|bz2)
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %patch -p0
    %{l_shtool} subst \
        -e '/LINENO: error: C[+]* preprocessor/{N;N;N;N;s/.*/:/;}' \
        -e 's;echo \$RENDER_PKG_ERRORS;succeeded=yes;g' \
        libXrender-%{V_xrender}/configure

%build
    ( cd renderext-%{V_render}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="-I. %{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --with-x \
          --x-includes=`%{l_rc} --query x11_incdir` \
          --x-libraries=`%{l_rc} --query x11_libdir` \
          --disable-shared
      %{l_make} %{l_mflags -O}
      %{l_shtool} mkdir -f -p -m 755 X11/extensions
      %{l_shtool} mkln -s *.h X11/extensions/
    ) || exit $?
    ( cd libXrender-%{V_xrender}
      PKG_CONFIG_PATH="`pwd`/../renderext-%{V_render}" \
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="-I`pwd`/../renderext-%{V_render} -I. %{l_cppflags}" \
      LDFLAGS="-L`pwd`/../renderext-%{V_render} %{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --with-x \
          --x-includes=`%{l_rc} --query x11_incdir` \
          --x-libraries=`%{l_rc} --query x11_libdir` \
          --disable-shared
      %{l_make} %{l_mflags -O}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd renderext-%{V_render}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    ( cd libXrender-%{V_xrender}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

