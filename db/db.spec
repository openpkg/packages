##
##  db.spec -- OpenPKG RPM Specification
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
%define       V_version  4.1.24
%define       V_revision 8

#   package information
Name:         db
Summary:      Berkeley-DB Library
URL:          http://www.sleepycat.com/
Vendor:       Keith Bostic
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        Database
License:      BSD
Version:      %{V_version}.%{V_revision}
Release:      20021119

#   list of sources
Source0:      http://www.sleepycat.com/update/snapshot/db-%{V_version}.tar.gz
Patch0:       http://www.sleepycat.com/update/%{V_version}/patch.%{V_version}.1
Patch1:       http://www.sleepycat.com/update/%{V_version}/patch.%{V_version}.2
Patch2:       http://www.sleepycat.com/update/%{V_version}/patch.%{V_version}.3
Patch3:       http://www.sleepycat.com/update/%{V_version}/patch.%{V_version}.4
Patch4:       http://www.sleepycat.com/update/%{V_version}/patch.%{V_version}.5
Patch5:       http://www.sleepycat.com/update/%{V_version}/patch.%{V_version}.6
Patch6:       http://www.sleepycat.com/update/%{V_version}/patch.%{V_version}.7
Patch7:       http://www.sleepycat.com/update/%{V_version}/patch.%{V_version}.8

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206
PreReq:       OpenPKG, openpkg >= 20020206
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

    Options: none

%prep
    %setup -q -n db-%{V_version}
    %patch0 -p0
    %patch1 -p0
    %patch2 -p0
    %patch3 -p0
    %patch4 -p0
    %patch5 -p0
    %patch6 -p0
    %patch7 -p0

%build
    cd build_unix
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ../dist/configure \
        --prefix=%{l_prefix} \
        --enable-compat185 \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd build_unix
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix} \
    )
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/docs
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/db_cxx.h
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/cxx_*.h
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

