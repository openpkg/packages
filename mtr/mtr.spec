##
##  mtr.spec -- OpenPKG RPM Package Specification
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
Name:         mtr
Summary:      Network Diagnostic Tool
URL:          http://www.bitwizard.nl/mtr/
Vendor:       BitWizard B.V.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Mapping
License:      GPL
Version:      0.72
Release:      20061013

#   package options
%option       with_x11   no

#   list of sources
Source0:      ftp://ftp.bitwizard.nl/mtr/mtr-%{version}.tar.gz
Patch0:       mtr.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, ncurses
PreReq:       OpenPKG, openpkg >= 20040130, ncurses
%if "%{with_x11}" == "yes"
BuildPreReq:  X11, gtk
PreReq:       X11, gtk
%endif
AutoReq:      no
AutoReqProv:  no

%description
    mtr combines the functionality of the traceroute(8) and ping(8)
    programs in a single network diagnostic tool.

%track
    prog mtr = {
        version   = %{version}
        url       = ftp://ftp.bitwizard.nl/mtr/
        regex     = mtr-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;getopt;my_getopt;g' \
        -e 's;my_getopt\.h;getopt.h;g' \
        mtr.c getopt*.[ch]
    %{l_shtool} subst \
        -e 's;autoconf;true;g' \
        -e 's;automake;true;g' \
        -e 's;autoheader;true;g' \
        configure
    echo 'ac_cv_lib_termcap_tgetent=no' >config.cache
    export CC="%{l_cc}"
    export CFLAGS="%{l_cflags -O}"
    export CPPFLAGS="%{l_cppflags}"
    export LDFLAGS="%{l_ldflags}"
    export LIBS=""
    case "%{l_platform -t}" in
        *-darwin* ) LIBS="$LIBS -lresolv"; CPPFLAGS="$CPPFLAGS -DNEED_NAMESER8_COMPAT" ;;
    esac
    ./configure -C \
        --prefix=%{l_prefix} \
        --disable-dependency-tracking \
%if "%{with_x11}" == "yes"
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir` \
        --with-gtk-prefix=%{l_prefix}
%else
        --without-x \
        --without-gtk
%endif
    %{l_shtool} subst \
        -e 's;^AUTOCONF =.*;AUTOCONF = true;' \
        -e 's;^AUTOMAKE =.*;AUTOMAKE = true;' \
        -e 's;^AUTOHEADER =.*;AUTOHEADER = true;' \
        Makefile

    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(4755,%{l_susr},%{l_musr}) %{l_prefix}/sbin/mtr'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

