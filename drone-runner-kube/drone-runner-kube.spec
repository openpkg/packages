##
##  drone-runner-kube.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg    1.0.0b9
%define       V_release 1.0.0-beta.9
%define       V_dist    20210902

#   package information
Name:         drone-runner-kube
Summary:      Continuous Integration (CI) Service: Kubernetes Runner
URL:          https://drone.io/
Vendor:       Drone.IO Inc.
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      %{V_opkg}.%{V_dist}
Release:      20210902

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/drone/drone-runner-kube-%{V_dist}.tar.xz
Source1:      rc.drone-runner-kube
Source2:      drone-runner-kube.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Drone is a Continuous Delivery system built on Docker container
    technology. Drone uses a simple YAML configuration file, a superset
    of docker-compose(1), to define and kubeute Pipelines inside Kubernetes
    containers. This is the Kubernetes runner.

%track
    prog drone-runner-kube:release = {
        version   = %{V_release}
        url       = https://github.com/drone-runners/drone-runner-kube/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog drone-runner-kube:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/drone/
        regex     = drone-runner-kube-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n drone-runner-kube

%build
    #   build program
    export GOPATH=`pwd`
    rm -rf $GOPATH/src/github.com/kube/distribution/vendor/github.com/opencontainers/go-digest
    cd $GOPATH/src/github.com/drone-runners/drone-runner-kube
    go build -v -o drone-runner-kube

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/drone-runner-kube \
        $RPM_BUILD_ROOT%{l_prefix}/var/drone-runner-kube/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/drone-runner-kube/run

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/drone-runners/drone-runner-kube/drone-runner-kube \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE drone-runner-kube.sh} $RPM_BUILD_ROOT%{l_prefix}/etc/drone-runner-kube/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.drone-runner-kube} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/drone-runner-kube' \
        '%config %attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/drone-runner-kube/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/drone-runner-kube/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/drone-runner-kube/*/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} drone-runner-kube status 2>/dev/null`
        [ ".$drone_server_active" = .yes ] && %{l_rc} drone-runner-kube restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove log files
        %{l_rc} drone-runner-kube stop 2>/dev/null
        rm -rf $RPM_INSTALL_PREFIX/var/drone-runner-kube/log/*  >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/drone-runner-kube/run/*  >/dev/null 2>&1 || true
    fi
    exit 0

