##
##  xchat.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_major 2.8
%define       V_minor 6

#   package information
Name:         xchat
Summary:      Graphical IRC Client
URL:          http://www.xchat.org/
Vendor:       Peter Zelezny
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        InstantMessaging
License:      GPL
Version:      %{V_major}.%{V_minor}
Release:      20080612

#   list of sources
Source0:      http://www.xchat.org/files/source/%{V_major}/xchat-%{version}.tar.bz2

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  gtk2, openssl, libiconv
PreReq:       gtk2, openssl, libiconv

%description
    Xchat is a graphical IRC client for UNIX operating systems.
    It runs under the X Window System and uses the GTK+ toolkit.

%track
    prog xchat = {
        version   = %{version}
        url       = http://www.xchat.org/files/source/
        regex     = \b(\d+\.\d+)/
        url       = http://www.xchat.org/files/source/__NEWVER__/
        regex     = xchat-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q

%build
    %{l_shtool} subst \
        -e '/`$PKG_CONFIG /s,--libs,--static --libs,' \
        -e '/`$pkgconfigpath /s,--libs,--static --libs,' \
        -e 's/-Wl,--version-script,[^"]*//' \
        configure
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    INSTALL="%{l_shtool} install -c " \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-openssl=%{l_prefix} \
        --with-libiconv-prefix=%{l_prefix} \
        --without-libintl-prefix \
        --disable-nls \
        --disable-ipv6 \
        --disable-python \
        --disable-perl \
        --disable-tcl \
        --disable-mmx
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

