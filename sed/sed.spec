##
##  sed.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         sed
Summary:      Stream Editor
URL:          http://www.gnu.org/software/sed/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Text
License:      GPL
Version:      4.1.4
Release:      20050216

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/sed/sed-%{version}.tar.gz
Patch0:       sed.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, bison
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    GNU sed reads the specified files or the standard input if no
    files are specified, makes editing changes according to a list of
    commands, and writes the results to the standard output.

%track
    prog sed = {
        version   = %{version}
        url       = ftp://ftp.gnu.org/gnu/sed/
        regex     = sed-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    case "%{l_platform -t}" in
        *-sunos5.6) %{l_shtool} subst -e 's;ISPRINT;isprint;g' sed/execute.c ;;
    esac
    ( echo "am_cv_func_iconv=no"
      echo "am_cv_lib_iconv=no"
      echo "ac_cv_header_libintl_h=no"
      echo "ac_cv_header_locale_h=no"
      echo "ac_cv_func_setlocale=no"
    ) >config.cache
    %{l_shtool} subst \
        -e "s;^\(all:*\) .*$;\1 sed.1;" \
        -e "s;^\(install:*\) .*$;\1 install-man1;" \
        doc/Makefile.in

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --with-included-regex \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix}
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

