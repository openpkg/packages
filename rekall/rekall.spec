##
##  rekall.spec -- OpenPKG RPM Specification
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

#   FIXME: rse: still doesn't link (feel free to fix ;-)

#   package version
%define       V_opkg   2.2.3.2
%define       V_dist   2.2.3-2
%define       V_subdir 2.2.3

#   package information
Name:         rekall
Summary:      RDBM Frontend Form GUI
URL:          http://www.rekallrevealed.org/
Vendor:       TheKompany
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        JUNK
Group:        Database
License:      GPL
Version:      %{V_opkg}
Release:      20050108

#   package options
%option       with_mysql  no
%option       with_pgsql  no

#   list of sources
Source0:      http://www.rekallrevealed.org/packages/rekall-%{V_dist}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, qt, python
PreReq:       OpenPKG, openpkg >= 20040130, X11, qt, python
%if "%{with_mysql}" == "yes"
BuildPreReq:  mysql
PreReq:       mysql
%endif
%if "%{with_pgsql}" == "yes"
BuildPreReq:  postgresql
PreReq:       postgresql
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Rekall is a RDBMS frontend GUI similar in concept to Microsoft Access.
    It currently supports the MySQL and PostgreSQL RDBMS.

%track
    prog rekall = {
        version   = %{V_dist}
        url       = http://www.rekallrevealed.org/packages/
        regex     = rekall-(2\.2\.__VER__)\.tar\.gz
    }

%prep
    %setup -q -n rekall-%{V_subdir}

%build
    %{l_shtool} subst \
        -e 's;/usr/include/python${SYSPYVER}/;%{l_prefix}/include/python/;g' \
        configure
    ( echo "ac_cv_have_kde=have_kde=no"
      echo "kde_cv_uic_plugins=yes"
      echo "ac_use_gui=qt3"
    ) >config.cache
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O} `%{l_prefix}/bin/pkg-config --cflags qt`" \
    CXXFLAGS="%{l_cxxflags -O} `%{l_prefix}/bin/pkg-config --cflags qt`" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="`%{l_prefix}/bin/pkg-config --libs qt`" \
    DCOPIDL=true \
    DCOPIDL2CPP=true \
    MCOPIDL=true \
    ARTSCCONFIG=true \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --includedir=%{l_prefix}/include \
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir` \
        --with-gui=qt3 \
        --without-arts \
        --with-qt-dir=%{l_prefix} \
        --with-qt-includes=%{l_prefix}/include/qt \
        --with-qt-libraries=%{l_prefix}/lib/qt \
%if "%{with_mysql}" == "yes"
        --enable-mysql \
        --with-mysql-includes=%{l_prefix}/include \
        --with-mysql-libraries=%{l_prefix}/lib \
%endif
%if "%{with_pgsql}" == "yes"
        --enable-pgsql \
        --with-pgsql-includes=%{l_prefix}/include \
        --with-pgsql-libraries=%{l_prefix}/lib \
%endif
        --disable-static \
        --enable-shared \
        --disable-threading \
        --disable-docs
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

