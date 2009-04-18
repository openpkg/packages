##
##  cadaver.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   FIXME: cs: build process of cadaver 0.23.0 needs to be reviewed
#   Despite the fact '--with-included-neon' is defined, it seems to
#   pick up parts of the neon package. If the version of neon is
#   incompatible with cadaver, in this case neon <= 0.26.4, build
#   of cadaver fails.

#   package information
Name:         cadaver
Summary:      Command-Line WebDAV client
URL:          http://www.webdav.org/cadaver/
Vendor:       Joe Orton
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Web
License:      GPL
Version:      0.23.2
Release:      20090125

#   list of sources
Source0:      http://www.webdav.org/cadaver/cadaver-%{version}.tar.gz
Patch0:       cadaver.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  ncurses, libxml, zlib, openssl, libiconv, readline, getopt
PreReq:       ncurses, libxml, zlib, openssl, libiconv, readline, getopt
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
        --mandir=%{l_prefix}/man \
        --with-libxml2 \
        --with-libs=%{l_prefix} \
        --with-included-neon \
        --with-ssl \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        mandir=$RPM_BUILD_ROOT%{l_prefix}/man
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

