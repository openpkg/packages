##
##  guile.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         guile
Summary:      GNU Scheme-based Extension Language
URL:          http://www.gnu.org/software/guile/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Language
License:      GPL
Version:      1.6.6
Release:      20041129

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/guile/guile-%{version}.tar.gz
Patch0:       guile.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, texinfo, gcc
PreReq:       OpenPKG, openpkg >= 20040130, libtool
AutoReq:      no
AutoReqProv:  no

%description
    Guile is an interpreter for the Scheme programming language,
    packaged as a library which can be incorperated into programs.

%track
    prog guile = {
        version   = %{version}
        url       = ftp://ftp.gnu.org/gnu/guile/
        regex     = guile-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    opt="%{l_cflags -O}"
    case "%{l_platform -t}" in
        *-sunos* ) opt="%{l_cflags}" ;;
    esac
    CC="%{l_cc}" \
    LD="%{l_prefix}/bin/ld" \
    CFLAGS="$opt" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared \
        --without-threads

    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT" || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libltdl*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/guile/*/ice-9/and-let\*.scm
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

