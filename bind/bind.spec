##
##  bind.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_opkg  9.4.1p1
%define       V_dist  9.4.1-P1

#   package information
Name:         bind
Summary:      Berkeley Internet Name Domain (BIND)
URL:          http://www.isc.org/sw/bind/
Vendor:       Internet Software Foundation
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        DNS
License:      ISC
Version:      %{V_opkg}
Release:      20071005

#   package options
%option       with_dnssec    yes
%option       with_threads   no
%option       with_libbind   no
%option       with_dlz_pgsql no
%option       with_dlz_mysql no
%option       with_dlz_ldap  no

#   list of sources
Source0:      ftp://ftp.isc.org/isc/bind9/%{V_dist}/bind-%{V_dist}.tar.gz
Source2:      db.root
Source3:      db.root.sh
Source4:      db.localhost
Source5:      db.localhost.ipv4
Source6:      db.localhost.ipv6
Source7:      named.conf
Source8:      rndc.conf
Source9:      rc.bind

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, make, pkgconfig
PreReq:       OpenPKG, openpkg >= 20060823
%if "%{with_dnssec}" == "yes"
BuildPreReq:  openssl
PreReq:       openssl
%endif
%if "%{with_dlz_pgsql}" == "yes"
BuildPreReq:  postgresql, openssl
PreReq:       postgresql, openssl
%endif
%if "%{with_dlz_mysql}" == "yes"
BuildPreReq:  mysql
PreReq:       mysql
%endif
%if "%{with_dlz_ldap}" == "yes"
BuildPreReq:  openldap, openssl
PreReq:       openldap, openssl
%endif
AutoReq:      no
AutoReqProv:  no
Conflicts:    powerdns

%description
    Berkeley Internet Name Domain (BIND) is an implementation of
    the Domain Name System (DNS) protocols and provides an openly
    redistributable reference implementation of the major components
    of the Domain Name System, including a Domain Name System server
    (named)

%track
    prog bind = {
        version   = %{V_dist}
        url       = ftp://ftp.isc.org/isc/bind9/
        regex     = (\d+\.\d+\.\d+(?:-P\d+)?)
        url       = ftp://ftp.isc.org/isc/bind9/__NEWVER__/
        regex     = bind-(\d+\.\d+\.\d+(?:-P\d+)?)\.tar\.gz
    }

%prep
    %setup -q -n bind-%{V_dist}

%build
    #   configure program
    %{l_shtool} subst \
        -e '/LINENO: error: C[+]* preprocessor/{N;N;N;N;s/.*/:/;}' \
        configure
    export CC="%{l_cc}"
    export CFLAGS="%{l_cflags -O} %{l_cppflags}"
    export LDFLAGS="%{l_ldflags}"
    export LIBS=""
%if "%{with_dlz_pgsql}" == "yes"
    CFLAGS="$CFLAGS %{l_cppflags postgresql .}"
%endif
%if "%{with_dnssec}" == "yes"
    LIBS="$LIBS `pkg-config openssl --libs`"
%endif
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/bind \
        --localstatedir=%{l_prefix}/var/bind \
%if "%{with_dnssec}" == "yes"
        --with-openssl=%{l_prefix} \
%else
        --without-openssl \
%endif
%if "%{with_libbind}" == "yes"
        --with-libbind \
%else
        --without-libbind \
%endif
%if "%{with_threads}" == "yes"
        --enable-threads \
%else
        --disable-threads \
%endif
%if "%{with_dlz_pgsql}" == "yes"
        --with-dlz-postgres=%{l_prefix} \
%endif
%if "%{with_dlz_mysql}" == "yes"
        --with-dlz-mysql=%{l_prefix} \
%endif
%if "%{with_dlz_ldap}" == "yes"
        --with-dlz-ldap=%{l_prefix} \
%endif
        --with-libtool \
        --disable-shared \
        --disable-nls

    #   build program
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT

    #   perform standard install procedure
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT

    #   strip down installation
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/isc-config.sh
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/man/man3

    #   install BIND9 ARM
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/bind
    %{l_shtool} install -c -m 644 \
        doc/arm/*.html $RPM_BUILD_ROOT%{l_prefix}/share/bind/

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.bind} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install a reasonable default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/bind
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE named.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/bind/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE rndc.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/bind/
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/bind/named.db
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE db.localhost} \
        %{SOURCE db.localhost.ipv4} \
        %{SOURCE db.localhost.ipv6} \
        %{SOURCE db.root} \
        %{SOURCE db.root.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/bind/named.db/

    #   create an empty var directory
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/bind

    #   determine the installed files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %attr(640,%{l_musr},%{l_rgrp}) %{l_prefix}/etc/bind/*.conf' \
        '%config %attr(775,%{l_musr},%{l_rgrp}) %{l_prefix}/etc/bind/named.db' \
        '%config %attr(644,%{l_musr},%{l_rgrp}) %{l_prefix}/etc/bind/named.db/*' \
        '%dir %attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/bind'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    if [ ! -f $RPM_INSTALL_PREFIX/etc/bind/rndc.key ]; then
        #   generate local rndc(8) key
        ( echo "Generating RSA key for RNDC operation in $RPM_INSTALL_PREFIX/etc/bind/rndc.key."
          echo "Please be patient, this takes a non-deterministic amount of time."
        ) | %{l_rpmtool} msg -b -t notice
        $RPM_INSTALL_PREFIX/sbin/rndc-confgen -a
        chown %{l_musr}:%{l_rgrp} $RPM_INSTALL_PREFIX/etc/bind/rndc.key
        chmod 640 $RPM_INSTALL_PREFIX/etc/bind/rndc.key
    fi

    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} bind status 2>/dev/null`
    [ ".$bind_active" = .yes ] && %{l_rc} bind restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} bind stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/etc/bind/rndc.key
    rm -f $RPM_INSTALL_PREFIX/var/bind/*
    exit 0

