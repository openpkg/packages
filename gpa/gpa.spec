##
##  gpa.spec -- OpenPKG RPM Package Specification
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
Name:         gpa
Summary:      GNU Pricacy Assistant
URL:          http://www.gnupg.org/gpa.html
Vendor:       Miguel Coca et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        PGP
License:      GPL
Version:      0.7.3
Release:      20061114

#   list of sources
Source0:      ftp://ftp.gnupg.org/gcrypt/alpha/gpa/gpa-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, pkgconfig
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  X11, gtk2, libiconv, gettext, gpgme, getopt
PreReq:       X11, gtk2, libiconv, gettext, gpgme, getopt
AutoReq:      no
AutoReqProv:  no

%description
    GNU Privacy Assistant (GPA) is a graphical user interface for the
    GNU Privacy Guard (GnuPG).

%track
    prog gpa = {
        version   = %{version}
        url       = ftp://ftp.gnupg.org/gcrypt/alpha/gpa/
        regex     = gpa-(__VER__)\.tar\.(gz|bz2)
    }

%prep
    %setup -q

%build
    %{l_shtool} subst \
        -e 's;gpgme_config_args="[^"]*";gpgme_config_args="";' \
        -e 's;LIBS="$LIBS $GPGME_LIBS";LIBS="$GPGME_LIBS $LIBS";' \
        configure
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="`gpg-error-config --libs`" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-libiconv-prefix=%{l_prefix} \
        --with-libintl-prefix=%{l_prefix} \
        --with-gpgme-prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/applications
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

