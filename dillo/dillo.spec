##
##  dillo.spec -- OpenPKG RPM Package Specification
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
Name:         dillo
Summary:      Small Graphical Web Browser
URL:          http://www.dillo.org/
Vendor:       The Dillo Team
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      GPL
Version:      0.8.6
Release:      20061015

#   list of sources
Source0:      http://www.dillo.org/download/dillo-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  x11, gtk, jpeg, png, zlib, openssl
PreReq:       x11, gtk, jpeg, png, zlib, openssl
AutoReq:      no
AutoReqProv:  no

%description
    Dillo is a small graphical web browser based on Gtk+.

%track
    prog dillo = {
        version   = %{version}
        url       = http://www.dillo.org/download/
        regex     = dillo-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;\(-lcrypto\) \(-lssl\);\2 \1;' \
        -e 's;\(LIBSSL_LIBS=\)"\(-lcrypto\) \(-lssl\)";\1"\3 \2";;' \
        configure
    %{l_shtool} subst \
        -e 's;^#undef ENABLE_SSL;#define ENABLE_SSL;' \
        dpi/https.c

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/dillo \
        --with-glib-prefix=%{l_prefix} \
        --with-gtk-prefix=%{l_prefix} \
        --with-jpeg-lib=%{l_prefix}/lib \
        --with-jpeg-inc=%{l_prefix}/include \
        --enable-png \
        --enable-jpeg \
        --enable-gif \
        --enable-ssl \
        --enable-cookies \
        --disable-dlgui \
        --disable-rtfl
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/dillo/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

