##
##  judy.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2026 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg 1.0.5
%define       V_dist 1.0.5-netdata2

#   package information
Name:         judy
Summary:      Judy Library
URL:          https://github.com/netdata/libjudy
Vendor:       Doug Baskinks
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Algorithm
License:      GPL
Version:      %{V_opkg}
Release:      20250726

#   list of sources
Source0:      https://github.com/netdata/libjudy/archive/refs/tags/v%{V_dist}.tar.gz
Patch0:       judy.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, autoconf, automake
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Judy is a C library that implements a dynamic array. Empty Judy
    arrays are declared with null pointers. A Judy array consumes memory
    only when populated yet can grow to take advantage of all available
    memory. Judy's key benefits are: scalability, performance, memory
    efficiency, and ease of use.

%track
    prog judy = {
        version   = %{version}
        url       = https://github.com/netdata/libjudy/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n libjudy-%{V_dist}
    %patch -p0

%build
    sh bootstrap
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

