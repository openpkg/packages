##
##  qdbm.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         qdbm
Summary:      Quick Database Manager
URL:          http://qdbm.sourceforge.net/
Vendor:       Mikio Hirabayashi
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Database
License:      LGPL
Version:      1.8.18
Release:      20041115

#   list of sources
Source0:      http://qdbm.sourceforge.net/qdbm-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    QDBM is a library of routines for managing a database. The database
    is a simple data file containing records, each is a pair of a key
    and a value. Every key and value is serial bytes with variable
    length. Both binary data and character string can be used as a key
    and a value. There is neither concept of data tables nor data types.
    Records are organized in hash table or B+ tree. Additionally, QDBM
    also provides NDBM and GDBM backward compatibility C APIs.

%track
    prog qdbm = {
        version   = %{version}
        url       = http://qdbm.sourceforge.net/
        regex     = qdbm-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    ( echo "ac_cv_lib_iconv_main=no"
      echo "ac_cv_lib_z_main=no"
    ) >config.cache
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --includedir=%{l_prefix}/include/qdbm \
        --disable-zlib \
        --disable-iconv \
        --enable-nowarn
    %{l_make} %{l_mflags -O} \
        MYLIBS="libqdbm.a"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        DESTDIR=$RPM_BUILD_ROOT \
        MYLIBS="libqdbm.a"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/qdbm/[A-Z]*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/qdbm/spex-ja.html
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

