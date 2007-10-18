##
##  db45.spec -- OpenPKG RPM Package Specification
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
%define       V_version  4.5.20
%define       V_revision 2

#   package information
Name:         db45
Summary:      Berkeley-DB Library (version 4.5)
URL:          http://www.oracle.com/database/berkeley-db.html
Vendor:       Keith Bostic
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      BSD
Version:      %{V_version}.%{V_revision}
Release:      20071018

#   list of sources
Source0:      http://download-uk.oracle.com/berkeley-db/db-%{V_version}.tar.gz
Source1:      db45.pc
Patch0:       db45.patch
Patch1:       http://www.oracle.com/technology/products/berkeley-db/db/update/%{V_version}/patch.%{V_version}.1
Patch2:       http://www.oracle.com/technology/products/berkeley-db/db/update/%{V_version}/patch.%{V_version}.2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    Berkeley DB is a programmatic toolkit that provides high-performance
    built-in database support for desktop and server applications and
    for information appliances. The Berkeley DB access methods include
    B+tree, Extended Linear Hashing, Fixed and Variable-length records,
    and Queues. Berkeley DB provides full transactional support,
    database recovery, online backups, and separate access to locking,
    logging and shared memory caching subsystems.

    NOTICE: THIS IS JUST A BACKWARD-COMPATIBILITY PACKAGE, PROVIDED
    FOR PACKAGES WHICH STILL REQUIRE DB 4.5.x.

%track
    prog db45 = {
        disabled
        comment   = "rse: no more DB 4.5.x will be released"
        version   = %{V_version}
        url       = http://www.oracle.com/technology/software/products/berkeley-db/index.html
        regex     = Berkeley\s+DB\s+(__VER__)\s+\.tar\.gz
    }

%prep
    %setup -q -n db-%{V_version}
    %patch -p0 -P 0 1 2
    %{l_shtool} subst \
        -e 's;\($(ar) cr .*\);\1 _udivdi3.o _muldi3.o _clz.o;' \
        -e 's;install_utilities install_docs;install_utilities;' \
        dist/Makefile.in

%build
    #   configure library
    mutex="no"
    case "%{l_platform -p}" in
        ix86-*   ) mutex="x86/gcc-assembly"   ;;
        ia64-*   ) mutex="ia64/gcc-assembly"  ;;
        sparc*-* ) mutex="Sparc/gcc-assembly" ;;
        ppc*-*   ) mutex="PPC/gcc-assembly"   ;;
        alpha*-* ) mutex="ALPHA/gcc-assembly" ;;
        *        ) mutex="UNIX/fcntl"         ;;
    esac
    cd build_unix
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    GREP="grep" \
    ../dist/configure \
        --prefix=%{l_prefix} \
        --includedir=%{l_prefix}/include/db45 \
        --libdir=%{l_prefix}/lib/db45 \
        --disable-compat185 \
        --disable-cxx \
        --disable-java \
        --with-mutex="$mutex" \
        --disable-shared

    #   build library
    ar -vx `%{l_cc} -print-libgcc-file-name` _udivdi3.o _muldi3.o _clz.o
    %{l_make} %{l_mflags -O}

%install
    #   install library
    rm -rf $RPM_BUILD_ROOT
    ( cd build_unix
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix} \
          includedir=$RPM_BUILD_ROOT%{l_prefix}/include/db45 \
          libdir=$RPM_BUILD_ROOT%{l_prefix}/lib/db45
    ) || exit $?

    #   strip down installation
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/db45/libdb-[0-9]*.a
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/db45/db_185.h
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/db45/db_cxx.h
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/db45/cxx_*.h

    #   cleanup namespace
    ( cd $RPM_BUILD_ROOT%{l_prefix}/bin
      for bin in db_*; do
          mv $bin `echo $bin | sed -e 's;^db_;db45_;'`
      done
    ) || exit $?

    #   install pkg-config configuration
    libs="-ldb"
    case "%{l_platform -t}" in
        *-sunos* ) libs="$libs -lrt" ;;
    esac
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        -e "s;@version@;%{version};" \
        -e "s;@libs@;$libs;" \
        %{SOURCE db45.pc} \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

