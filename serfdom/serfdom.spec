##
##  serfdom.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_serfdom_base  0.7.0
%define       V_serfdom_snap  20160806

#   package information
Name:         serfdom
Summary:      Service Orchestration and Management Tool
URL:          http://www.serfdom.io/
Vendor:       Armon Dadgar, Mitchell Hashimoto
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MPL
Version:      %{V_serfdom_snap}
Release:      20160806

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/serfdom/serfdom-%{V_serfdom_snap}.tar.gz
Source1:      rc.serfdom
Source2:      serf.json
Source3:      serf.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Serf is a decentralized solution for service discovery and
    orchestration that is lightweight, highly available, and fault
    tolerant.

%track
    prog serfdom = {
        version   = %{V_serfdom_snap}
        url       = http://download.openpkg.org/components/versioned/serfdom/
        regex     = serfdom-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n serfdom

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/hashicorp/serf
    go build -ldflags "-X main.GitCommit master" -x -o bin/serf

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/serfdom \
        $RPM_BUILD_ROOT%{l_prefix}/var/serfdom/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/serfdom/run

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/hashicorp/serf/bin/serf \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/serf

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.serfdom} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE serf.json} $RPM_BUILD_ROOT%{l_prefix}/etc/serfdom/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE serf.sh} $RPM_BUILD_ROOT%{l_prefix}/etc/serfdom/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/serfdom/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/serfdom/*'

%files -f files

%clean

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} serfdom status 2>/dev/null`
    [ ".$serfdom_active" = .yes ] && %{l_rc} serfdom restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} serfdom stop 2>/dev/null
    rm -rf $RPM_INSTALL_PREFIX/var/serfdom/log/*  >/dev/null 2>&1 || true
    rm -rf $RPM_INSTALL_PREFIX/var/serfdom/run/*  >/dev/null 2>&1 || true
    exit 0

