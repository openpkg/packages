##
##  db6.spec -- OpenPKG RPM Package Specification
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
Name:         db6
Summary:      Berkeley-DB Library
URL:          http://www.oracle.com/database/berkeley-db.html
Vendor:       Keith Bostic
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      BSD
Version:      6.2.23
Release:      20160515

#   package options
%option       with_pthreads no
%option       with_compat   no
%option       with_cxx      no

#   list of sources
Source0:      http://download.oracle.com/berkeley-db/db-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc
PreReq:       OpenPKG, openpkg >= 20160101
%if "%{with_cxx}" == "yes"
BuildPreReq:  gcc::with_cxx = yes
%endif
Provides:     db = %{version}

%description
    Berkeley DB is a programmatic toolkit that provides high-performance
    built-in database support for desktop and server applications and
    for information appliances. The Berkeley DB access methods include
    B+tree, Extended Linear Hashing, Fixed and Variable-length records,
    and Queues. Berkeley DB provides full transactional support,
    database recovery, online backups, and separate access to locking,
    logging and shared memory caching subsystems.

%track
    prog db = {
        version   = %{version}
        url       = http://www.oracle.com/technetwork/database/database-technologies/berkeleydb/downloads/index.html
        regex     = db-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n db-%{version}

%build
    #   configure library
%if "%{with_pthreads}" == "yes"
    mutex="POSIX/pthreads"
%else
    mutex="no"
    case "%{l_platform -p}" in
        amd64-*  ) mutex="x86_64/gcc-assembly";;
        ix86-*   ) mutex="x86/gcc-assembly"   ;;
        ia64-*   ) mutex="ia64/gcc-assembly"  ;;
        sparc*-* ) mutex="Sparc/gcc-assembly" ;;
        ppc*-*   ) mutex="PPC/gcc-assembly"   ;;
        alpha*-* ) mutex="ALPHA/gcc-assembly" ;;
        *        ) mutex="UNIX/fcntl"         ;;
    esac
%endif
    cd build_unix
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
%if "%{with_cxx}" == "yes"
    CXX="%{l_cxx}" \
    CXXFLAGS="%{l_cxxflags -O}" \
%endif
    GREP="grep" \
    ../dist/configure \
        --prefix=%{l_prefix} \
%if "%{with_compat}" == "yes"
        --enable-compat185 \
%else
        --disable-compat185 \
%endif
%if "%{with_cxx}" == "yes"
        --enable-cxx \
%else
        --disable-cxx \
%endif
        --disable-java \
        --with-mutex="$mutex" \
        --disable-shared

    #   build library
    %{l_make} %{l_mflags -O}

%install
    #   install library
    ( cd build_unix
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix}
    ) || exit $?

    #   strip down installation
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/docs
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libdb-[0-9]*.a
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libdb_cxx-[0-9]*.a
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
%if "%{with_compat}" == "no"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/db_185.h
%endif
%if "%{with_cxx}" == "no"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/db_cxx.h
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/cxx_*.h
%endif

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

