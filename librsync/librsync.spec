##
##  librsync.spec -- OpenPKG RPM Package Specification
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
Name:         librsync
Summary:      Delta Compression of Octet Streams
URL:          https://librsync.github.io/
Vendor:       Martin Pool
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        PLUS
Group:        Filesystem
License:      LGPL
Version:      2.3.2
Release:      20210410

#   package options
%option       with_compression  no

#   list of sources
Source0:      https://github.com/librsync/librsync/archive/v%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  popt
PreReq:       popt
%if "%{with_compression}" == "yes"
BuildPreReq:  zlib, bzip2
PreReq:       zlib, bzip2
%endif

%description
    The librsync library implements network delta-compression of
    streams and files. The algorithm is similar to that used in the
    rsync(1) and xdelta(2) programs, but specialized for transfer of
    arbitrary-length octet streams. Unlike most diff programs, librsync
    does not require access to both of the files on the same machine,
    but rather only a short "signature" of the old file and the
    complete contents of the new file.

%track
    prog librsync = {
        version   = %{version}
        url       = https://github.com/librsync/librsync/releases
        regex     = v(__VER__)\.tar\.gz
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
        -DPOPT_INCLUDE_DIRS=%{l_prefix}/include \
        -DPOPT_LIBRARIES=%{l_prefix}/lib/libpopt.a \
%if "%{with_compression}" == "yes"
        -DENABLE_COMPRESSION=ON \
        -DBZIP2_INCLUDE_DIR=%{l_prefix}/include \
        -DBZIP2_LIBRARIES=%{l_prefix}/lib/libbz2.a \
        -DZLIB_INCLUDE_DIRS=%{l_prefix}/include \
        -DZLIB_LIBRARIES=%{l_prefix}/lib/libz.a \
%else
        -DENABLE_COMPRESSION=OFF \
%endif
        -DBUILD_SHARED_LIBS=OFF \
        ..
    %{l_make} %{l_mflags}

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/include \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man3
    %{l_shtool} install -c -s -m 775 \
        build/rdiff $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        doc/rdiff.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        build/librsync.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        doc/librsync.3 $RPM_BUILD_ROOT%{l_prefix}/man/man3/
    %{l_shtool} install -c -m 644 \
        src/librsync.h \
        src/librsync_export.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

