##
##  heartbeat.spec -- OpenPKG RPM Specification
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
Name:         heartbeat
Summary:      High-Availability Communication Daemon
URL:          http://www.linux-ha.org/heartbeat/
Vendor:       Alan Roberston
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        System
License:      GPL
Version:      1.2.3
Release:      20040923

#   list of sources
Source0:      http://www.linux-ha.org/download/heartbeat-%{version}.tar.gz
Source1:      ha.cf
Source2:      haresources
Source3:      authkeys
Source4:      rc.heartbeat
Patch0:       heartbeat.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl, pkgconfig, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130, perl
BuildPreReq:  libnet, libxml, uuid, glib, snmp, curl, openssl, gettext, libiconv, getopt
PreReq:       libnet, libxml, uuid, glib, snmp, curl, openssl, gettext, libiconv, getopt
AutoReq:      no
AutoReqProv:  no

%description
    The heartbeat program is one of the core components of the Linux
    High-Availability (Linux-HA) project. It provides "warm" failover
    between two nodes in either automatic or controll way. It uses
    redundant communication links via Ethernet or serial line in
    broadcast, multicast and unicast mode.

%track
    prog heartbeat = {
        version   = %{version}
        url       = http://www.linux-ha.org/download/
        regex     = heartbeat-(\d+\.[02468]\.\d+)\.tar\.gz
    }

%prep
    #   unpack and patch package
    %setup -q
    %patch -p0
    %{l_shtool} subst -s -q \
        -e 's;/ha\.d/;/;g' \
        -e 's;/ha\.d;;g' \
        `find . -type f -print`

%build
    #   configure package
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lintl -liconv -lgetopt" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/heartbeat \
        --with-initdir=%{l_prefix}/etc/rc.d \
        --with-group-name=%{l_musr} \
        --with-group-id=%{l_muid} \
        --with-ccmuser-name=%{l_musr} \
        --with-ccmuser-id=%{l_muid} \
        --disable-shared

    #   build package components
    %{l_make} %{l_mflags -O}

%install
    #   install package components
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"

    #   strip down installation
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/etc/heartbeat/README.config
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/lib*.*
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/*.sh
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/etc/heartbeat/logrotate.d
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/heartbeat/cts
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/man/man8/*ldirectord*.8
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/sbin/*ldirectord*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/pils
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/stonith
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/heartbeat/plugins
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/var/lib
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/var/run
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/heartbeat/heartbeat \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/heartbeat
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/heartbeat/apphbd \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/apphbd
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/heartbeat/ipfail \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/ipfail
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/heartbeat/hb_* \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/heartbeat/ha_* \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install default configuration files
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE ha.cf} %{SOURCE haresources} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/heartbeat/
    %{l_shtool} install -c -m 600 %{l_value -s -a} \
        %{SOURCE authkeys} $RPM_BUILD_ROOT%{l_prefix}/etc/heartbeat/

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.heartbeat} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

