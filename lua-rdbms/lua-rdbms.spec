##
##  lua-rdbms.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2008 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_lua    5.1
%define       V_rdbms  2.1.1
%define       V_subdir 2686

#   package information
Name:         lua-rdbms
Summary:      Lua Extension: RDBMS Bindings
URL:          http://luaforge.net/projects/luasql/
Vendor:       Kepler Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_rdbms}
Release:      20080608

#   package options
%define       with_sqlite  yes
%define       with_pgsql   yes
%define       with_mysql   yes

#   list of sources
Source0:      http://luaforge.net/frs/download.php/%{V_subdir}/luasql-%{V_rdbms}.tar.gz
Patch0:       lua-rdbms.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  lua
PreReq:       lua
%if "%{with_sqlite}" == "yes"
BuildPreReq:  sqlite
PreReq:       sqlite
%endif
%if "%{with_pgsql}" == "yes"
BuildPreReq:  postgresql
PreReq:       postgresql
%endif
%if "%{with_mysql}" == "yes"
BuildPreReq:  mysql
PreReq:       mysql
%endif
AutoReq:      no
AutoReqProv:  no

%description
    This is the Lua extension package for binding the Unix Socket API.

%track
    prog lua-rdbms = {
        version   = %{V_rdbms}
        url       = http://luaforge.net/frs/?group_id=12
        regex     = luasql-(__VER__)\.tar\.gz
    }
    prog lua-rdbms:subdir = {
        version   = %{V_subdir}
        url       = http://luaforge.net/frs/?group_id=12
        regex     = download\.php/(\d+)/luasql-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n luasql-%{V_rdbms}
    %patch -p0

%build
%if "%{with_sqlite}" == "yes"
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        PREFIX="%{l_prefix}" \
        T="sqlite3" \
        DRIVER_INCS="%{l_cppflags}" \
        DRIVER_LIBS="%{l_ldflags} -lsqlite3"
%endif
%if "%{with_pgsql}" == "yes"
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        PREFIX="%{l_prefix}" \
        T="postgres" \
        DRIVER_INCS="%{l_cppflags postgresql .} `pg_config --cppflags`" \
        DRIVER_LIBS="%{l_ldflags} -lpq `pg_config --ldflags` `pg_config --libs`"
%endif
%if "%{with_mysql}" == "yes"
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        PREFIX="%{l_prefix}" \
        T="mysql" \
        DRIVER_INCS="%{l_cppflags mysql .} `mysql_config --include`" \
        DRIVER_LIBS="%{l_ldflags} `mysql_config --libs`"
%endif

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua} \
        $RPM_BUILD_ROOT%{l_prefix}/share/lua/doc/rdbms
%if "%{with_sqlite}" == "yes"
    %{l_shtool} install -c -m 644 \
        src/sqlite3.so $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua}/sqlite.so
%endif
%if "%{with_pgsql}" == "yes"
    %{l_shtool} install -c -m 644 \
        src/postgres.so $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua}/pgsql.so
%endif
%if "%{with_mysql}" == "yes"
    %{l_shtool} install -c -m 644 \
        src/mysql.so $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua}/mysql.so
%endif
    %{l_shtool} install -c -m 644 \
        doc/us/* $RPM_BUILD_ROOT%{l_prefix}/share/lua/doc/rdbms/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%doc %{l_prefix}/share/lua/doc/rdbms/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

