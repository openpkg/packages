##
##  unqlite.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
Name:         unqlite
Summary:      Embedded Transactional NoSQL Database Library
URL:          http://unqlite.org/
Vendor:       Symisc Systems
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      BSD
Version:      1.1.9
Release:      20180930

#   list of sources
Source0:      https://github.com/symisc/unqlite/archive/%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101

%description
    UnQLite is a in-process software library which implements a
    self-contained, serverless, zero-configuration, transactional NoSQL
    database engine. UnQLite is a document store database similar to
    MongoDB, Redis, CouchDB etc. as well a standard Key/Value store
    similar to BerkeleyDB, LevelDB, etc. UnQLite is an embedded NoSQL
    (Key/Value store and Document-store) database engine. Unlike most
    other NoSQL databases, UnQLite does not have a separate server
    process. UnQLite reads and writes directly to ordinary disk files.
    A complete database with multiple collections, is contained in a
    single disk file. The database file format is cross-platform, you
    can freely copy a database between 32-bit and 64-bit systems or
    between big-endian and little-endian architectures.

%track
    prog unqlite = {
        version   = %{version}
        url       = https://github.com/symisc/unqlite/releases
        regex     = (__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    mkdir build
    cd build
    cmake \
        -DCMAKE_BUILD_TYPE="Release" \
        -DCMAKE_INSTALL_PREFIX="%{l_prefix}" \
        -DCMAKE_C_COMPILER="%{l_cc}" \
        -DCMAKE_C_FLAGS="%{l_cflags} %{l_cppflags}" \
        -DCMAKE_EXE_LINKER_FLAGS="%{l_ldflags}" \
        ..
    %{l_make} %{l_mflags}

%install
    (   cd build
        %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

