##
##  mysqlcc.spec -- OpenPKG RPM Specification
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
Name:         mysqlcc
Summary:      MySQL Control Center
URL:          http://www.mysql.com/products/mysqlcc/
Vendor:       MySQL AB
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Database
License:      GPL
Version:      0.9.4
Release:      20040518

#   list of sources
Source0:      http://sunsite.informatik.rwth-aachen.de/mysql/Downloads/MySQLCC/mysqlcc-%{version}-src.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130, X11
BuildPreReq:  mysql >= 4.0.0, qt, zlib
PreReq:       mysql >= 4.0.0, qt, zlib
AutoReq:      no
AutoReqProv:  no

%description
    MySQL Control Center is a graphical MySQL administration client
    based on Trolltech's Qt toolkit.

%track
    prog mysqlcc = {
        version   = %{version}
        url       = http://dev.mysql.com/downloads/mysqlcc.html
        regex     = mysqlcc-(__VER__)-src\.tar\.gz
    }

%prep
    %setup -q -n mysqlcc-%{version}-src
    %{l_shtool} subst \
        -e 's;^\(QMAKESPEC=\)$QTDIR\(\/.*\)$;\1%{l_prefix}/share/qt\2;' \
        configure
    %{l_shtool} subst \
        -e 's;^\([ 	]*INCLUDEPATH[ 	]*+=.*\)\(\\[ 	]*\)$;\1 %{l_prefix}/include/qt \2;' \
        mysqlcc.pro.in

%build
    #   translate target names into qmake system types
    case "%{l_platform -t}" in
        *-freebsd* ) host=freebsd-g++; LIBS="-lm" ;;
        *-linux*   ) host=linux-g++;   LIBS="-lm" ;;
        *-sunos*   ) host=solaris-g++; LIBS="-lm -lnsl -lsocket" ;;
        *          ) host=`uname | tr A-Z a-z`-g++ ;;
    esac
    echo "ac_cv_host=\"$host\"" >./config.cache

    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags qt}" \
    LDFLAGS="%{l_ldflags mysql}" \
    LIBS="$LIBS" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --with-mysql-include=%{l_prefix}/include/mysql \
        --with-mysql-lib=%{l_prefix}/lib/mysql \
        --with-qt=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        mysqlcc $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

