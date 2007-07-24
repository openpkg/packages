##
##  pinentry.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         pinentry
Summary:      Interactive PIN Entry Dialogs
URL:          http://www.gnupg.org/related_software/pinentry/
Vendor:       R. Bihlmeyer, W. Koch, S. Hansen, M. Brinkmann
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Terminal
License:      GPL
Version:      0.7.3
Release:      20070724

#   package options
%option       with_x11  no

#   list of sources
Source0:      ftp://ftp.gnupg.org/gcrypt/pinentry/pinentry-%{version}.tar.gz
Patch0:       pinentry.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  ncurses, libiconv
PreReq:       ncurses, libiconv
%if "%{with_x11}" == "yes"
BuildPreReq:  gtk2
PreReq:       gtk2
%endif
AutoReq:      no
AutoReqProv:  no

%description
    PINentry is a collection of simple PIN or passphrase entry dialogs
    which utilize the Assuan protocol as described by the GnuPG
    and Aegypten projects. It allows applications like GnuPG to
    interactively request PINs or passphrases.

%track
    prog pinentry = {
        version   = %{version}
        url       = ftp://ftp.gnupg.org/gcrypt/pinentry/
        regex     = pinentry-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags ncurses .}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --infodir=%{l_prefix}/info \
        --enable-pinentry-curses \
        --enable-fallback-curses \
        --with-ncurses-include-dir=%{l_prefix}/include/ncurses \
%if "%{with_x11}" == "yes"
        --with-x \
        --enable-pinentry-gtk2 \
%else
        --disable-pinentry-gtk2 \
%endif
        --disable-pinentry-gtk \
        --disable-pinentry-qt \
        --disable-threading
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

