##
##  pidgin.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_dist 2.2.1
%define       V_opkg 2.2.1

#   package information
Name:         pidgin
Summary:      Graphical Instant Messaging Client
URL:          http://www.pidgin.im/
Vendor:       Sean Egan et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        InstantMessaging
License:      GPL
Version:      %{V_opkg}
Release:      20070930

#   list of sources
Source0:      http://switch.dl.sourceforge.net/pidgin/pidgin-%{V_dist}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  gtk2, gnutls, gcrypt, gpg-error, zlib, perl, ncurses
PreReq:       gtk2, gnutls, gcrypt, gpg-error, zlib, perl, ncurses
AutoReq:      no
AutoReqProv:  no

%description
    Pidgin (formerly Gaim) is a multi-protocol Instant Messaging
    (IM) client. It is compatible with AIM and ICQ (Oscar protocol),
    MSN Messenger, Yahoo!, IRC, Jabber, Gadu-Gadu, SILC, GroupWise
    Messenger, and Zephyr networks.

%track
    prog pidgin = {
        version   = %{V_dist}
        url       = http://prdownloads.sourceforge.net/pidgin/
        regex     = pidgin-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n pidgin-%{V_dist}

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} -pthread" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lgnutls -lgcrypt -ltasn1 -lgpg-error -lz" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --datadir=%{l_prefix}/share/pidgin \
        --enable-gnutls=yes \
        --enable-nss=no \
        --enable-perl
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/pidgin/applications
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

