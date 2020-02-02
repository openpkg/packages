##
##  drone-controller.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2020 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg  1.6.5
%define       V_dist  20200202

#   package information
Name:         drone-controller
Summary:      Continuous Integration (CI) Service: Controller Server
URL:          https://drone.io/
Vendor:       Drone.IO Inc.
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      %{V_opkg}.%{V_dist}
Release:      20200202

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/drone/drone-%{V_dist}.tar.xz
Source1:      rc.drone-controller
Source2:      drone-controller.sh
Patch0:       drone-controller.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Drone is a Continuous Delivery system built on Docker container
    technology. Drone uses a simple YAML configuration file, a superset
    of docker-compose(1), to define and execute Pipelines inside Docker
    containers. This is the Controller component.

%track
    prog drone-controller:release = {
        version   = %{V_opkg}
        url       = https://github.com/drone/drone/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog drone-controller:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/drone/
        regex     = drone-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n drone
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    rm -rf $GOPATH/src/github.com/docker/distribution/vendor/github.com/opencontainers/go-digest
    cd $GOPATH/src/github.com/drone/drone
    go build -v -o drone-controller ./cmd/drone-controller

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/drone-controller \
        $RPM_BUILD_ROOT%{l_prefix}/var/drone-controller/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/drone-controller/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/drone-controller/db

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/drone/drone/drone-controller \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE drone-controller.sh} $RPM_BUILD_ROOT%{l_prefix}/etc/drone-controller/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.drone-controller} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/drone-controller' \
        '%config %attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/drone-controller/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/drone-controller/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/drone-controller/*/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} drone-controller status 2>/dev/null`
        [ ".$drone_server_active" = .yes ] && %{l_rc} drone-controller restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove log files
        %{l_rc} drone-controller stop 2>/dev/null
        rm -rf $RPM_INSTALL_PREFIX/var/drone-controller/log/*  >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/drone-controller/run/*  >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/drone-controller/db/*   >/dev/null 2>&1 || true
    fi
    exit 0

