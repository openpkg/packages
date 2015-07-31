##
##  lmdb.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         lmdb
Summary:      Lightning Memory-Mapped Database Manager (LMDB)
URL:          http://symas.com/mdb/
Vendor:       Symas
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Libraries
License:      BSD-style
Version:      0.9.15
Release:      20150731

#   list of sources
Source0:      https://github.com/LMDB/lmdb/archive/LMDB_%{version}.tar.gz
Patch0:       lmdb.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101
PreReq:       OpenPKG, openpkg >= 20140101

%description
    LMDB is an ultra-fast, ultra-compact key-value embedded data store
    developed by Symas for the OpenLDAP Project. It uses memory-mapped
    files, so it has the read performance of a pure in-memory database
    while still offering the persistence of standard disk-based
    databases, and is only limited to the size of the virtual address
    space, (it is not limited to the size of physical RAM).

%track
    prog lmdb = {
        version   = %{version}
        url       = https://github.com/LMDB/lmdb/releases
        regex     = LMDB_(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n lmdb-LMDB_%{version}
    %patch -p0

%build
    cd libraries/liblmdb/
    %{l_make} %{l_mflags -O} \
        CC="%{l_cc} -pthread" \
        CFLAGS="%{l_cflags -O}" \
        CPPFLAGS="%{l_cppflags}" \
        LDFLAGS="%{l_ldflags}"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/include \
        $RPM_BUILD_ROOT%{l_prefix}/lib
    %{l_shtool} install -c -m 644 \
        libraries/liblmdb/liblmdb.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        libraries/liblmdb/lmdb.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/
    %{l_shtool} install -c -s -m 755 \
        libraries/liblmdb/mdb_copy \
        libraries/liblmdb/mdb_dump \
        libraries/liblmdb/mdb_load \
        libraries/liblmdb/mdb_stat \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        libraries/liblmdb/mdb_copy.1 \
        libraries/liblmdb/mdb_dump.1 \
        libraries/liblmdb/mdb_load.1 \
        libraries/liblmdb/mdb_stat.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

