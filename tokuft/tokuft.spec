##
##  tokuft.spec -- OpenPKG RPM Package Specification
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
Name:         tokuft
Summary:      Transactional Fractal-Tree Based Key-Value Store
URL:          https://github.com/Tokutek/ft-index
Vendor:       Tokutek
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      GPL
Version:      7.5.7
Release:      20150516

#   list of sources
Source0:      https://github.com/Tokutek/ft-index/archive/tokudb-%{version}.tar.gz
Patch0:       tokuft.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes, cmake, ctags
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  libexecinfo, zlib
PreReq:       libexecinfo, zlib

%description
    TokuFT is a high-performance, transactional fractal-tree based
    key-value store, used in the TokuDB storage engine for MySQL and
    MariaDB and in TokuMX, the high-performance MongoDB distribution.
    TokuFT is provided as a library with an interface similar to
    Berkeley DB.

%track
    prog tokuft = {
        version   = %{version}
        url       = https://github.com/Tokutek/ft-index/releases
        regex     = tokudb-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n ft-index-tokudb-%{version}
    %patch -p0

%build
    DESTDIR=$RPM_BUILD_ROOT%{l_prefix} \
    cmake \
        -DCMAKE_BUILD_TYPE="Release" \
        -DCMAKE_INSTALL_PREFIX="%{l_prefix}" \
        -DCMAKE_C_COMPILER="%{l_cc}" \
        -DCMAKE_CXX_COMPILER="%{l_cxx}" \
        -DCMAKE_C_FLAGS="%{l_cflags} %{l_cppflags}" \
        -DCMAKE_CXX_FLAGS="%{l_cxxflags} %{l_cppflags}" \
        -DCMAKE_EXE_LINKER_FLAGS="%{l_ldflags}" \
        -DBUILD_TESTING="OFF" \
        -DUSE_VALGRIND="OFF" \
        -DZLIB_INCLUDE_DIR="%{l_prefix}/include" \
        -DZLIB_LIBRARY="%{l_prefix}/lib/libz.a" \
        .
    %{l_make} %{l_mflags}

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/*.so
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/libtokufractaltree_static.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/libtokufractaltree.a
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/libtokuportability_static.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/libtokuportability.a
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/tokuft
    mv  $RPM_BUILD_ROOT%{l_prefix}/include/*.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/tokuft/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

