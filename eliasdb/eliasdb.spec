##
##  eliasdb.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg  1.4.0
%define       V_dist  20220826

#   package information
Name:         eliasdb
Summary:      Graph Database
URL:          https://golang.github.io/eliasdb/
Vendor:       Matthias Ladkau
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      MPL
Version:      %{V_opkg}.%{V_dist}
Release:      20220826

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/eliasdb/eliasdb-%{V_dist}.tar.xz
Source1:      eliasdb.config.json
Source2:      rc.eliasdb

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    EliasDB is a graph-based database which aims to provide a
    lightweight solution for projects which want to store their data as
    a graph. EliasDB does not require any third-party libraries.

%track
    prog eliasdb:release = {
        version   = %{V_opkg}
        url       = https://github.com/krotik/eliasdb/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog eliasdb:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/eliasdb/
        regex     = eliasdb-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n eliasdb

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/krotik/eliasdb
    go build -v -o eliasdb cli/eliasdb.go

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/eliasdb/ssl \
        $RPM_BUILD_ROOT%{l_prefix}/share/eliasdb \
        $RPM_BUILD_ROOT%{l_prefix}/var/eliasdb/db \
        $RPM_BUILD_ROOT%{l_prefix}/var/eliasdb/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/eliasdb/log

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/krotik/eliasdb/eliasdb \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE eliasdb.config.json} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/eliasdb/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.eliasdb} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/eliasdb/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/eliasdb/ssl' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/share/eliasdb' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/eliasdb/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} eliasdb status 2>/dev/null`
        [ ".$eliasdb_active" = .yes ] && %{l_rc} eliasdb restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove log files
        %{l_rc} eliasdb stop 2>/dev/null
        rm -rf $RPM_INSTALL_PREFIX/var/eliasdb/log/* >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/eliasdb/run/* >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/eliasdb/db/*  >/dev/null 2>&1 || true
    fi
    exit 0

