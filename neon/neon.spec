##
##  neon.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         neon
Summary:      HTTP and WebDAV client library
URL:          http://www.webdav.org/neon/
Vendor:       Joe Orton
Packager:     The OpenPKG Project
Distribution: OpenPKG [PLUS]
Group:        Web
License:      LGPL
Version:      0.23.8
Release:      20030228

#   list of sources
Source0:      http://www.webdav.org/neon/neon-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, libxml, openssl, zlib, libiconv
PreReq:       OpenPKG, openpkg >= 20020206, libxml, openssl, zlib, libiconv
AutoReq:      no
AutoReqProv:  no

%description
    neon is an HTTP and WebDAV client library with a C interface.
    It supports persistent connections, RFC2617 basic and digest
    authentication, proxy support, SSL/TLS support, XML parsing, WebDAV
    resource manipulation, WebDAV metadata support, etc.

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="-I%{l_prefix}/include -I%{l_prefix}/include/libxml2/libxml" \
    LDFLAGS="-L%{l_prefix}/lib" \
    XML2_CONFIG="%{l_prefix}/bin/xml2-config" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-libs=%{l_prefix}/lib \
        --with-ssl \
        --with-libxml2 \
        --with-zlib \
        --disable-shared \
        --enable-static
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install install-man DESTDIR=$RPM_BUILD_ROOT
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

