##
##  gcc2.spec -- OpenPKG RPM Specification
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
Name:         gcc2
Summary:      Old GNU C/C++ Compiler (2.95)
URL:          http://gcc.gnu.org/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Compiler
License:      GPL
Version:      2.95.3
Release:      20040207

#   list of sources
Source0:      ftp://gcc.gnu.org/pub/gcc/releases/gcc-%{version}/gcc-%{version}.tar.bz2
Patch0:       gcc2.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    The GNU Compiler Collection (GCC) provides C and C++ compilers.
    This is an old version of GCC. Do not use it unless you have a good
    reason.

%track
    prog gcc2 = {
        version   = %{version}
        url       = ftp://gcc.gnu.org/pub/gcc/releases/
        regex     = (gcc-2\.(.*))
        url       = ftp://gcc.gnu.org/pub/gcc/releases/__NEWVER__/
        regex     = gcc-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n gcc-%{version}
    %patch -p0
    #   fix --with-local-prefix in advance
    find . -type f -print |\
        xargs %{l_shtool} subst -v -s -e "s;/gcc-lib;/gcc2-lib;g"

%build
    #   configure the package
    mkdir obj
    cd obj
    options=""
    case "%{l_platform -t}" in
       *-linux* | *-freebsd* ) options="--with-gnu-as --with-gnu-ld" ;;
    esac
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags}" \
    ../configure \
        --prefix=%{l_prefix} \
        --exec-prefix=%{l_prefix} \
        --with-gxx-include-dir=%{l_prefix}/include/g++2 \
        --with-local-prefix=%{l_prefix}/lib/gcc2-lib \
        --enable-languages="c,c++" \
        --disable-shared \
        --disable-threads \
        $options

    #   build the package
    %{l_make} %{l_mflags} \
        MAKE="%{l_make} %{l_mflags}" \
        CFLAGS='-O' \
        LIBCFLAGS='-g -O2' \
        LIBCXXFLAGS='-g -O2 -fno-implicit-templates' \
        bootstrap-lean

%install
    rm -rf $RPM_BUILD_ROOT
    triple=`./config.guess`
    triple=`./config.sub $triple`
    cd obj

    #   redirect to temporary build root
    %{l_shtool} subst -v -s \
        -e "s;^\\(prefix[ 	]*=\\).*;\\1 $RPM_BUILD_ROOT%{l_prefix};" \
        -e "s;^\\(exec_prefix[ 	]*=\\).*;\\1 $RPM_BUILD_ROOT%{l_prefix};" \
        -e "s;^\\(gcc_gxx_include_dir[ 	]*=\\).*;\\1 $RPM_BUILD_ROOT%{l_prefix}/include/g++2;" \
        -e "s;^\\(gxx_include_dir[ 	]*=\\).*;\\1 $RPM_BUILD_ROOT%{l_prefix}/include/g++2;" \
        -e "s;^\\(local_prefix[ 	]*=\\).*;\\1 $RPM_BUILD_ROOT%{l_prefix}/lib/gcc2-lib;" \
        `find . -name Makefile -type f -print`

    #   make sure the install procedure doesn't compile anything
    #   (or else we would have wrong paths hard-coded in the programs)
    %{l_shtool} subst -v -s \
        -e 's;^install-cpp:.*;install-cpp:;' \
        -e 's;^install-common:.*;install-common: installdirs lang.install-common;' \
        -e 's;^install-driver:.*;install-driver:;' \
        -e 's;^install-libgcc:.*;install-libgcc: installdirs;' \
        -e 's;^install-build:.*;install-build:;' \
        -e 's;^install-collect2:.*;install-collect2: installdirs;' \
        -e 's;^install-assert-h:.*;install-assert-h: installdirs;' \
        -e 's;^\(install-.*:.*\) all *\(.*\)$;\1\2;' \
        gcc/Makefile gcc/*/Makefile

    #   make sure the Makefiles are not re-generated
    for file in `find . -name config.status -print`; do
        ( echo "#!/bin/sh"
          echo ":"
        ) >$file
    done

    #   run the standard installation procedure
    %{l_make} %{l_mflags} install

    #   strip the installation
    mv $RPM_BUILD_ROOT%{l_prefix}/$triple/include/* \
       $RPM_BUILD_ROOT%{l_prefix}/lib/gcc2-lib/$triple/%{version}/include/ >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/$triple
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/*-gcc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    for prog in cc1 cc1plus collect2 cpp; do
        strip $RPM_BUILD_ROOT%{l_prefix}/lib/gcc2-lib/$triple/%{version}/$prog >/dev/null 2>&1 || true
    done

    #   rename files
    ( cd $RPM_BUILD_ROOT%{l_prefix}/bin
      for file in *; do
          mv ${file} ${file}2
      done
    ) || exit $?
    ( cd $RPM_BUILD_ROOT%{l_prefix}/info
      for file in *; do
          mv ${file} `echo ${file} | sed -e 's;^\([^.]*\)\(\..*\)$;\12\2;'`
      done
    ) || exit $?
    ( cd $RPM_BUILD_ROOT%{l_prefix}/man/man1
      for file in *; do
          mv ${file} `echo ${file} | sed -e 's;^\([^.]*\)\(\..*\)$;\12\2;'`
      done
    ) || exit $?

    #   cleanup tree
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libiberty.a
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/gcc2-lib/$triple/%{version}/libstdc++.a
    mv $RPM_BUILD_ROOT%{l_prefix}/lib/libstdc++.a* \
       $RPM_BUILD_ROOT%{l_prefix}/lib/gcc2-lib/$triple/%{version}/libstdc++.a

    #   create file list
    %{l_rpmtool} files -v -o$RPM_BUILD_DIR/gcc-%{version}/files -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

