##
##  gcrypt.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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

%define       V_gcrypt      1.1.42
%define       V_gpg_error   0.3

#   package information
Name:         gcrypt
Summary:      Cryptography Library
URL:          ftp://ftp.gnupg.org/gcrypt/alpha/libgcrypt/
Vendor:       Werner Koch et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Cryptography
License:      LGPL
Version:      %{V_gcrypt}
Release:      20030806

#   list of sources
Source0:      ftp://ftp.gnupg.org/gcrypt/alpha/libgcrypt/libgcrypt-%{V_gcrypt}.tar.gz
Source1:      ftp://ftp.gnupg.org/gcrypt/alpha/libgpg-error/libgpg-error-%{V_gpg_error}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, make, gcc
PreReq:       OpenPKG, openpkg >= 20020206
BuildPreReq:  libiconv, gettext
PreReq:       libiconv, gettext
AutoReq:      no
AutoReqProv:  no

%description
    GCrypt is the split-out cryptography library from GnuPG.

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %{l_shtool} subst \
        -e 's;/usr/local;%{prefix};g' \
        */configure

%build
    ( cd libgpg-error-%{V_gpg_error}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ./configure \
          --cache-file=./config.cache \
          --prefix=%{l_prefix} \
          --disable-shared
      %{l_make} %{l_mflags -O}
    ) || exit $?

    gpgerror="$RPM_BUILD_DIR/gcrypt-%{version}/libgpg-error-%{V_gpg_error}/src"

    ( cd libgcrypt-%{V_gcrypt}
      ( echo "ac_cv_lib_pthread_pthread_create=no"
        echo "ac_cv_lib_pth_pth_version=no"
      ) >config.cache
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O} -I$gpgerror" \
      ./configure \
          --cache-file=./config.cache \
          --prefix=%{l_prefix} \
          --disable-shared
      %{l_make} %{l_mflags -O}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd libgpg-error-%{V_gpg_error}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    ( cd libgcrypt-%{V_gcrypt}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?

    #   fixup gcrypt config script for compatibility
    %{l_shtool} subst \
        -e 's;^libs=.*;libs="-lgcrypt -lgpg-error -lintl -liconv";' \
        $RPM_BUILD_ROOT%{l_prefix}/bin/libgcrypt-config

    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/aclocal'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

