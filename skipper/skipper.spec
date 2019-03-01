##
##  skipper.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2019 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg  0.10.181
%define       V_dist  20190301

#   package information
Name:         skipper
Summary:      Reverse Proxy Server
URL:          https://opensource.zalando.com/skipper/
Vendor:       Zalando
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      Apache
Version:      %{V_opkg}.%{V_dist}
Release:      20190301

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/skipper/skipper-%{V_dist}.tar.xz
Source1:      rc.skipper
Source2:      skipper.cfg
Source3:      skipper.eskip

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Skipper is an HTTP router and reverse proxy for service composition.
    It's designed to handle >300k HTTP route definitions with detailed
    lookup conditions, and flexible augmentation of the request flow
    with filters. It can be used out of the box or extended with custom
    lookup, filter logic and configuration sources.

%track
    prog skipper:release = {
        version   = %{V_opkg}
        url       = https://github.com/zalando/skipper/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }
    prog skipper:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/skipper/
        regex     = skipper-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n skipper

%build
    #   build program
    export GOPATH=`pwd`
    go build -v -o eskip   src/github.com/zalando/skipper/cmd/eskip/*.go
    go build -v -o skipper src/github.com/zalando/skipper/cmd/skipper/*.go

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/skipper \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/var/skipper/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/skipper/run

    #   install program
    %{l_shtool} install -c -s -m 755 \
        skipper eskip $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE skipper.cfg} $RPM_BUILD_ROOT%{l_prefix}/etc/skipper/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE skipper.eskip} $RPM_BUILD_ROOT%{l_prefix}/etc/skipper/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.skipper} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/skipper/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/skipper/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} skipper status 2>/dev/null`
        [ ".$skipper_active" = .yes ] && %{l_rc} skipper restart
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    if [ $1 -eq 0 ]; then
        %{l_rc} skipper stop 2>/dev/null
        rm -f $RPM_INSTALL_PREFIX/var/skipper/log/* >/dev/null 2>&1 || true
        rm -f $RPM_INSTALL_PREFIX/var/skipper/run/* >/dev/null 2>&1 || true
    fi
    exit 0

