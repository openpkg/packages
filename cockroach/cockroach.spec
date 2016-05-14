##
##  cockroach.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_cockroach_base 20160514
%define       V_cockroach_snap 20160514

#   package information
Name:         cockroach
Summary:      Scalable, Geo-Replicated, Transactional SQL Database
URL:          http://www.cockroachlabs.com/
Vendor:       Spencer Kimball & Peter Mattis
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Network
License:      Apache
Version:      %{V_cockroach_base}
Release:      20160515

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/cockroach/cockroach-%{V_cockroach_snap}.tar.xz
Source1:      rc.cockroach
Source2:      cockroach-sql.sh
Patch0:       cockroach.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, go
PreReq:       OpenPKG, openpkg >= 20140101

%description
    CockroachDB is a distributed SQL database built on top of a
    transactional and consistent key/value store. The primary design
    goals are support for ACID transactions, horizontal scalability,
    and survivability, hence the name. CockroachDB implements a
    RAFT consensus algorithm for consistency. It aims to tolerate
    disk, machine, rack, and even datacenter failures with minimal
    latency disruption and no manual intervention. CockroachDB nodes
    (RoachNodes) are symmetric; a design goal is homogenous deployment
    (one binary) with minimal configuration.

%track
    prog cockroach:release = {
        version   = %{V_cockroach_base}
        url       = https://github.com/cockroachdb/cockroach/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog cockroach:snapshot = {
        version   = %{V_cockroach_snap}
        url       = http://download.openpkg.org/components/versioned/cockroach/
        regex     = cockroach-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n cockroach
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    export CGO_CFLAGS="%{l_cflags} -Wno-deprecated-declarations"
    export CGO_CXXFLAGS="%{l_cxxflags} -Wno-deprecated-declarations"
    export CGO_LDFLAGS="%{l_ldflags} -lstdc++ -lm"
    cd src/github.com/cockroachdb/cockroach
    go build -x -ldflags "-extldflags '-Wl,-zmuldefs'" -o cockroach

    #   build manual pages
    ./cockroach gen man

    #   build bash autocomplete script
    ./cockroach gen autocomplete

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/cockroach \
        $RPM_BUILD_ROOT%{l_prefix}/var/cockroach/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/cockroach/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/cockroach/db

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/cockroachdb/cockroach/cockroach \
        $RPM_BUILD_ROOT%{l_prefix}/bin/cockroach

    #   install wrapper script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE cockroach-sql.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/cockroach-sql

    #   install manual pages
    %{l_shtool} install -c -m 644 \
        src/github.com/cockroachdb/cockroach/man/man1/*.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/

    #   install bash autocomplete script
    %{l_shtool} install -c -m 644 \
        src/github.com/cockroachdb/cockroach/cockroach.bash \
        $RPM_BUILD_ROOT%{l_prefix}/etc/cockroach/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.cockroach} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/cockroach/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/cockroach' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/cockroach/*'

%files -f files

%clean

%post
    if [ $1 -eq 1 ]; then
        #   on initial installation, create database and certs/keys
        echo "Generating Certificates/Keys" | %{l_rpmtool} msg -b -t notice
        su - %{l_rusr} -c \
            "$RPM_INSTALL_PREFIX/bin/cockroach cert create-ca \
                --ca-cert=$RPM_INSTALL_PREFIX/etc/cockroach/ca.crt \
                --ca-key=$RPM_INSTALL_PREFIX/etc/cockroach/ca.key"
        su - %{l_rusr} -c \
            "$RPM_INSTALL_PREFIX/bin/cockroach cert create-node \
                --ca-cert=$RPM_INSTALL_PREFIX/etc/cockroach/ca.crt \
                --ca-key=$RPM_INSTALL_PREFIX/etc/cockroach/ca.key \
                --cert=$RPM_INSTALL_PREFIX/etc/cockroach/server.crt \
                --key=$RPM_INSTALL_PREFIX/etc/cockroach/server.key \
                127.0.0.1 localhost"
        su - %{l_rusr} -c \
            "$RPM_INSTALL_PREFIX/bin/cockroach cert create-client \
                --ca-cert=$RPM_INSTALL_PREFIX/etc/cockroach/ca.crt \
                --ca-key=$RPM_INSTALL_PREFIX/etc/cockroach/ca.key \
                --cert=$RPM_INSTALL_PREFIX/etc/cockroach/client.crt \
                --key=$RPM_INSTALL_PREFIX/etc/cockroach/client.key \
                root"
    elif [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} cockroach status 2>/dev/null`
        [ ".$cockroach_active" = .yes ] && %{l_rc} cockroach restart
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    if [ $1 -eq 0 ]; then
        %{l_rc} cockroach stop 2>/dev/null
        rm -f  $RPM_INSTALL_PREFIX/etc/cockroach/*     >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/var/cockroach/log/* >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/var/cockroach/run/* >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/cockroach/db/*  >/dev/null 2>&1 || true
    fi
    exit 0

