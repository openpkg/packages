##
##  p11kit.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2026 OpenPKG Project <http://openpkg.org/>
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
Name:         p11kit
Summary:      PKCS-11 Library
URL:          https://p11-glue.github.io/p11-glue/p11-kit.html
Vendor:       Stef Walter
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Cryptography
License:      BSD
Version:      0.23.20
Release:      20200312

#   list of sources
Source0:      https://github.com/p11-glue/p11-kit/releases/download/%{version}/p11-kit-%{version}.tar.xz
Patch0:       p11kit.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, pkgconfig
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  libtasn1, libffi
PreReq:       libtasn1, libffi

%description
    Provides a way to load and enumerate PKCS#11 modules. Provides a
    standard configuration setup for installing PKCS#11 modules in such
    a way that they're discoverable.

%track
    prog p11kit = {
        version   = %{version}
        url       = https://github.com/p11-glue/p11-kit/releases
        regex     = p11-kit-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n p11-kit-%{version}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lffi" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-shared \
        --enable-static \
        --enable-trust-module \
        --with-libffi \
        --without-trust-paths \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    mv  $RPM_BUILD_ROOT%{l_prefix}/etc/pkcs11/pkcs11.conf.example \
        $RPM_BUILD_ROOT%{l_prefix}/etc/pkcs11/pkcs11.conf
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libp11-kit.la
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libp11-kit.so*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/p11-kit-proxy.so
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gtk-doc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/pkcs11/*'

%files -f files

%clean

