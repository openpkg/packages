##
##  powerdns.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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

#   FIXME: mlelstv: JUNK because not well tested and no config

#   package information
Name:         powerdns
Summary:      PowerDNS high performance authoritative-only name server
URL:          http://www.powerdns.com/products/powerdns/
Vendor:       PowerDNS.COM BV
Packager:     The OpenPKG Project
Distribution: OpenPKG [JUNK]
Group:        DNS
License:      GPL
Version:      2.9.10
Release:      20030703

#   package options
%option       with_fsl   yes
%option       with_pipe  no
%option       with_mysql no
%option       with_pgsql no

#   list of sources
Source0:      http://downloads.powerdns.com/releases/pdns-%{version}.tar.gz
Source1:      rc.powerdns
Source2:      fsl.powerdns
Source3:      powerdnssetup

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030415
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl
PreReq:       fsl
%endif
%if "%{with_mysql}" == "yes"
BuildPreReq:  MYSQL
%endif
%if "%{with_pgsql}" == "yes"
BuildPreReq:  postgresql, postgresql::with_cxx = yes
%endif
PreReq:       OpenPKG, openpkg >= 20030415
%if "%{with_mysql}" == "yes"
PreReq:       MYSQL
%endif
%if "%{with_pgsql}" == "yes"
PreReq:       postgresql, postgresql::with_cxx = yes
%endif
AutoReq:      no
AutoReqProv:  no
Provides:     DNS
Conflicts:    bind, bind8

%description
    The PowerDNS name server is a modern, advanced and high performance
    authoritative-only nameserver. It is written from scratch and
    conforms to all the relevant DNS standards documents. The PowerDNS
    name server utilizes a flexible backend architecture which can
    access DNS information from any data source. This includes file
    formats, Bind zone files, relational databases or LDAP directories.
    By connecting directly to a database, no 'reloading' is needed.
    Changes committed to the database are effective immediately. If you
    have specific needs for your DNS infrastructure then you can use the
    Backend Developers Kit to write the 'glue' between PowerDNS and your
    data or logic.

%prep
    %setup -q -n pdns-%{version}

%build
    MODULES=""
%if "%{with_pipe}" == "yes"
    MODULES="$MODULES pipe"
%endif
%if "%{with_mysql}" == "yes"
    MODULES="$MODULES gmysql"
%endif
%if "%{with_pgsql}" == "yes"
    MODULES="$MODULES gpgsql"
%endif
    MODULES=`echo "$MODULES" | sed 's;^ ;;'`
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O} -DDLLIMPORT=" \
    CPPFLAGS="%{l_cppflags} -DDLLIMPORT=" \
    LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}"
    LIBS="%{l_fsl_libs}"
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/powerdns \
%if "%{with_mysql}" == "yes"
        --enable-mysql \
        --with-mysql=%{l_prefix} \
%else
        --disable-mysql \
%endif
%if "%{with_pgsql}" == "yes"
        --enable-pgsql \
        --with-pgsql=%{l_prefix} \
        --with-pgsql-includes=%{l_prefix}/include/libpq++ \
        --with-pgsql-lib=%{l_prefix}/lib \
%else
        --disable-pgsql \
%endif
        --with-modules="$MODULES" \
        --with-dynmodules="" \
        --disable-shared
         %{l_make} %{l_mflags -O} \
            CXXFLAGS="%{l_cxxflags -O} -DDLLIMPORT= -DHAVE_NAMESPACE_STD" \
            CPPFLAGS="%{l_cppflags} -DDLLIMPORT= -DHAVE_NAMESPACE_STD"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"

    #   Clean up installation
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib

    #   Setup config file
    mv  $RPM_BUILD_ROOT%{l_prefix}/etc/powerdns/pdns.conf-dist \
        $RPM_BUILD_ROOT%{l_prefix}/etc/powerdns/pdns.conf
    %{l_shtool} subst \
        -e 's;@l_prefix@;%{l_prefix};g' \
        $RPM_BUILD_ROOT%{l_prefix}/etc/powerdns/pdns.conf

    #   Creating run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_susr@;%{l_susr};g' \
        -e 's;@l_rusr@;%{l_rusr};g' \
        -e 's;@l_rgrp@;%{l_rgrp};g' \
        %{SOURCE rc.powerdns} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   Install setup script
    %{l_shtool} mkdir -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin
    %{l_shtool} install -c -m 755 \
        %{SOURCE powerdnssetup} $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   OSSP fake syslog library
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE fsl.%{name}} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/powerdns

    strip $RPM_BUILD_ROOT%{l_prefix}/bin/*  >/dev/null 2>&1 || true
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%attr(775,%{l_musr},%{l_rgrp}) %{l_prefix}/var/powerdns' \
        '%config %{l_prefix}/etc/fsl/fsl.%{name}' \
        '%config %attr(0600,root,%{l_mgrp}) %{l_prefix}/etc/powerdns/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

