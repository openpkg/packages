##
##  pgadmin.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         pgadmin
Summary:      PostgreSQL Administration GUI
URL:          http://www.pgadmin.org/
Vendor:       Dave Page et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      Artistic
Version:      1.6.1
Release:      20061213

#   list of sources
Source0:      ftp://ftp.postgresql.org/pub/pgadmin3/release/v%{version}/src/pgadmin3-%{version}.tar.gz
Patch0:       pgadmin.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  X11, wx >= 2.8.0, postgresql, openssl, libxml, libxslt
PreReq:       X11, wx >= 2.8.0, postgresql, openssl, libxml, libxslt
AutoReq:      no
AutoReqProv:  no

%description
    pgAdmin III is a comprehensive database design and management
    graphical user interface for the PostgreSQL RDBMS.

%track
    prog pgadmin = {
        version   = %{version}
        url       = ftp://ftp.de.postgresql.org/mirror/postgresql/pgadmin3/release/
        regex     = v(\d+\.\d+\.\d+)
        url       = ftp://ftp.de.postgresql.org/mirror/postgresql/pgadmin3/release/v__NEWVER__/src/
        regex     = pgadmin3-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n pgadmin3-%{version}
    %patch -p0

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O} `wx-config --cxxflags`" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="`wx-config --libs` `wx-config --libs stc ogl` -lpq -lssl -lcrypto -lcrypt `pkg-config gtk+-2.0 --static --libs`" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-wx-version=2.8 \
        --with-wx=%{l_prefix} \
        --with-wx-config=wx-config \
        --with-pgsql-include=%{l_prefix}/include/postgresql \
        --with-pgsql=%{l_prefix} \
        --with-libxml2=%{l_prefix} \
        --with-libxslt=%{l_prefix} \
        --enable-static
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

