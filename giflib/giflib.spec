##
##  giflib.spec -- OpenPKG RPM Package Specification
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

#   package versions
%define       V_main      4.1.4
%define       V_giflib    4.1.4
%define       V_libungif  4.1.4

#   package information
Name:         giflib
Summary:      Graphics Interchange Format Library
URL:          http://sourceforge.net/projects/libungif/
Vendor:       Gershon Elbor, Eric S. Raymond, Toshio Kuratomi
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Graphics
License:      LGPL
Version:      %{V_main}
Release:      20061013

#   package options
%option       with_tools  no

#   list of sources
Source0:      http://switch.dl.sourceforge.net/sourceforge/libungif/giflib-%{V_giflib}.tar.gz
Source1:      http://switch.dl.sourceforge.net/sourceforge/libungif/libungif-%{V_libungif}.tar.gz
Patch0:       giflib.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, autoconf
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    These are manipulation libraries for Graphics Interchange Format
    (GIF) images. This package contains both giflib (supports
    compression but requires licensing) and libungif (supports no
    compression, hence does not require licensing). Both are source and
    binary compatible.

%track
    prog giflib:giflib = {
        version   = %{V_giflib}
        url       = http://prdownloads.sourceforge.net/libungif/
        regex     = giflib-(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog giflib:libungif = {
        version   = %{V_libungif}
        url       = http://prdownloads.sourceforge.net/libungif/
        regex     = libungif-(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %patch -p0 -d giflib-%{V_giflib}

%build
    ( cd giflib-%{V_giflib}
      %{l_prefix}/bin/autoconf
      %{l_prefix}/bin/autoheader
      echo "ac_cv_lib_X11_main=no" >config.cache
      AUTOCONF="true" \
      AUTOHEADER="true" \
      AUTOMAKE="true" \
      ACLOCAL="true" \
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      GREP="grep" \
      ./configure \
          --cache-file=./config.cache \
          --prefix=%{l_prefix} \
          --without-x \
          --disable-shared
      %{l_make} %{l_mflags -O}
    ) || exit $?
    ( cd libungif-%{V_libungif}
      echo "ac_cv_lib_X11_main=no" >config.cache
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      GREP="grep" \
      ./configure \
          --cache-file=./config.cache \
          --prefix=%{l_prefix} \
          --without-x \
          --disable-shared
      %{l_make} %{l_mflags -O}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd libungif-%{V_libungif}
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?
    ( cd giflib-%{V_giflib}
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?
%if "%{with_tools}" != "yes"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/bin
%endif
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

