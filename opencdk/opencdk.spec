##
##  opencdk.spec -- OpenPKG RPM Specification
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
Name:         opencdk
Summary:      OpenPGP Library
URL:          http://www.winpt.org/opencdk.html
Vendor:       Timo Schulz
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Cryptography
License:      GPL
Version:      0.5.5
Release:      20040620

#   list of sources
Source0:      ftp://gnutls.hellug.gr/pub/gnutls/opencdk/opencdk-%{version}.tar.bz2
Patch0:       opencdk.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcrypt >= 1.1.43, zlib, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130, gcrypt >= 1.1.43, zlib
AutoReq:      no
AutoReqProv:  no

%description
    This library provide basic parts of the OpenPGP message format.

%track
    prog opencdk = {
        version   = %{version}
        url       = ftp://gnutls.hellug.gr/pub/gnutls/opencdk/
        regex     = opencdk-(__VER__)\.tar\.(gz|bz2)
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;<malloc\.h>;<stdlib.h>;g' \
        src/*.c

%build
    defs=""
    case "%{l_platform -t}" in
        *-sunos* ) defs="-DNEED_VASPRINTF" ;;
    esac
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags} $defs" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="`%{l_prefix}/bin/gpg-error-config --libs`" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-libgcrypt-prefix=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

