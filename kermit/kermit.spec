##
##  kermit.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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
%define       V_major  8.0
%define       V_minor  206

#   package information
Name:         kermit
Summary:      The KERMIT Communication Package
URL:          http://www.kermit-project.org/
Vendor:       Columbia Univerity
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        Communication
License:      GPL
Version:      %{V_major}.%{V_minor}
Release:      20021031

#   list of sources
Source0:      ftp://kermit.columbia.edu/kermit/archives/cku%{V_minor}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, gcc
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no

%description
    C-Kermit is a combined serial and network communication software package
    offering a consistent, medium-independent, cross-platform approach to
    connection establishment, terminal sessions, file transfer, character-set
    translation, numeric and alphanumeric paging, and automation of
    communication tasks.

    Options: none

%prep
    %setup -q -c -n kermit-%{version}

%build
    %{l_shtool} subst \
        -e 's;-g -O;-g;g' \
        -e 's;ln -s;ln;g' \
        makefile
    case "%{l_target}" in
        *-freebsd*    ) os="freebsd4"   ;;
        *-solaris2.7* ) os="solaris7g"  ;;
        *-solaris2.8* ) os="solaris8g"  ;;
        *-solaris*    ) os="solaris2xg" ;;
        *-linux*      ) os="linux"      ;;
    esac
    %{l_make} %{l_mflags} -f makefile \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        BINDIR=%{l_prefix}/bin \
        MANDIR=%{l_prefix}/man/man1 MANEXT=1 \
        INFODIR=%{l_prefix}/share/kermit \
        $os

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/kermit
    %{l_make} %{l_mflags} -f makefile \
        BINDIR=$RPM_BUILD_ROOT%{l_prefix}/bin \
        MANDIR=$RPM_BUILD_ROOT%{l_prefix}/man/man1 MANEXT=1 \
        INFODIR=$RPM_BUILD_ROOT%{l_prefix}/share/kermit \
        install
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/ckermit.ini
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

