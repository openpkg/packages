##
##  dcronio.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         dcronio
Summary:      Distributed Cron Service
URL:          http://dcron.io/
Vendor:       Victor Castell
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      LGPL
Version:      20150817
Release:      20150817

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/dcron/dcron-%{version}.tar.xz
Source1:      rc.dcronio

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, go
PreReq:       OpenPKG, openpkg >= 20140101

%description
    Dcron is a system service that runs scheduled jobs at given
    intervals or times, just like the cron unix service but distributed
    in several machines in a cluster. If a machine fails (the leader), a
    follower will take over and keep running the scheduled jobs without
    human intervention. Dcron is based on EtcD.

%track
    prog dcronio = {
        version   = %{version}
        url       = http://download.openpkg.org/components/versioned/dcron/
        regex     = dcron-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n dcron

%build
    #   build program
    export GOPATH=`pwd`
    go build -x -o dcron src/github.com/victorcoder/dcron/*.go

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/var/dcronio/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/dcronio/log

    #   install program
    %{l_shtool} install -c -s -m 755 \
        dcron $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.dcronio} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/dcronio/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} dcronio status 2>/dev/null`
        [ ".$dcronio_active" = .yes ] && %{l_rc} dcronio restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove log files
        %{l_rc} dcronio stop 2>/dev/null
        rm -rf $RPM_INSTALL_PREFIX/var/dcronio/log/* >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/dcronio/run/* >/dev/null 2>&1 || true
    fi
    exit 0

