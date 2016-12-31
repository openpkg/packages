##
##  cobol.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         cobol
Summary:      GNU COBOL to C Compiler
URL:          http://www.gnu.org/software/gnucobol/
Vendor:       Roger While, Keisuke Nishida
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      GPL
Version:      1.1
Release:      20140209

#   list of sources
Source0:      http://ftp.gnu.org/gnu/gnucobol/gnu-cobol-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, flex, bison, gcc
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  libiconv, ncurses, gettext, gmp, db
PreReq:       libiconv, ncurses, gettext, gmp, db

%description
    GNU Cobol is a free COBOL compiler, which translates COBOL programs
    to C code and compiles it using a native C compiler.

%track
    prog cobol = {
        version   = %{version}
        url       = http://ftp.gnu.org/gnu/gnucobol/
        regex     = gnu-cobol-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n gnu-cobol-%{version}

%build
    CC="%{l_cc} %{l_cflags -O}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-cc="%{l_prefix}/bin/gcc" \
        --with-db
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

