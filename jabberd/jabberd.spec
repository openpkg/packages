##
##  jabberd.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_major 1.4
%define       V_minor 3

#   package information
Name:         jabberd
Summary:      Jabber Daemon
URL:          http://jabberd.jabberstudio.org/
Vendor:       Jabber Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      JOSL/GPL
Version:      %{V_major}.%{V_minor}
Release:      20040730

#   list of sources
Source0:      http://jabberd.jabberstudio.org/%{V_major}/dist/jabberd-%{version}.tar.gz
Source1:      rc.jabberd
Patch0:       jabberd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  pth, openssl
PreReq:       pth, openssl
AutoReq:      no
AutoReqProv:  no

%description
    JabberD is the original server implementation for the Jabber instant
    messaging platform.

%track
    prog jabberd:jabber = {
        version   = %{version}
        url       = http://jabberd.jabberstudio.org/1.4/
        regex     = jabberd-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;^\(JHOME=`pwd`\);#\1;' \
        -e 's;\(-I\$ssldir/include\)/openssl;\1;' \
        configure

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags pth}" \
    LDFLAGS="%{l_ldflags pth}" \
    prefix=%{l_prefix} \
    JHOME=%{l_prefix}/var/jabberd \
    ./configure \
        --enable-ssl
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/jabberd \
        $RPM_BUILD_ROOT%{l_prefix}/lib/jabberd \
        $RPM_BUILD_ROOT%{l_prefix}/var/jabberd
    %{l_shtool} install -c -s -m 755 \
        jabberd/jabberd \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -m 644 \
        -e 's;\./jsm/jsm\.so;%{l_prefix}/lib/jabberd/jsm.so;g' \
        -e 's;\./xdb_file/xdb_file\.so;%{l_prefix}/lib/jabberd/xdb_file.so;g' \
        -e 's;\./pthsock/pthsock_client\.so;%{l_prefix}/lib/jabberd/pthsock_client.so;g' \
        -e 's;\./dnsrv/dnsrv\.so;%{l_prefix}/lib/jabberd/dnsrv.so;g' \
        -e 's;\./dialback/dialback\.so;%{l_prefix}/lib/jabberd/dialback.so;g' \
        -e 's;\./jabber\.pid;%{l_prefix}/var/jabberd/jabberd.pid;g' \
        jabber.xml $RPM_BUILD_ROOT%{l_prefix}/etc/jabberd/
    %{l_shtool} install -c -m 755 \
        jsm/jsm.so \
        xdb_file/xdb_file.so \
        pthsock/pthsock_client.so \
        dnsrv/dnsrv.so \
        dialback/dialback.so \
        $RPM_BUILD_ROOT%{l_prefix}/lib/jabberd/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.jabberd} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/jabberd/*' \
        '%dir %attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jabberd'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} jabberd status 2>/dev/null`
    [ ".$jabberd_active" = .yes ] && %{l_rc} jabberd restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} jabberd stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/jabberd/*.log* >/dev/null 2>&1 || true
    exit 0

