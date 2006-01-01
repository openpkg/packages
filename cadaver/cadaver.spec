##
##  cadaver.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         cadaver
Summary:      Command-Line WebDAV client
URL:          http://www.webdav.org/cadaver/
Vendor:       Joe Orton
Packager:     OpenPKG
Distribution: OpenPKG
Class:        PLUS
Group:        Web
License:      GPL
Version:      0.22.3
Release:      20060101

#   list of sources
Source0:      http://www.webdav.org/cadaver/cadaver-%{version}.tar.gz
Patch0:       cadaver.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  ncurses, libxml, zlib, openssl, libiconv, readline, getopt, neon
PreReq:       ncurses, libxml, zlib, openssl, libiconv, readline, getopt, neon
AutoReq:      no
AutoReqProv:  no

%description
    Cadaver is a command-line WebDAV client for Unix. It supports
    file upload, download, on-screen display, namespace operations
    (move/copy), collection creation and deletion, and locking
    operations.

%track
    prog cadaver = {
        version   = %{version}
        url       = http://www.webdav.org/cadaver/
        regex     = cadaver-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    echo 'ac_cv_func_getopt_long=yes' >config.cache
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lgetopt -lssl -lcrypto" \
    XML2_CONFIG="%{l_prefix}/bin/xml2-config" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --with-libxml2 \
        --with-neon=%{l_prefix} \
        --with-libs=%{l_prefix} \
        --with-ssl
    %{l_shtool} subst -e 's;lib/getopt1;lib/getopt1.o lib/getopt;' Makefile
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install prefix=$RPM_BUILD_ROOT%{l_prefix}
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

