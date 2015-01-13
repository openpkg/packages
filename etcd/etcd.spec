##
##  etcd.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_opkg   2.0.0rc1
%define       V_dist   2.0.0-rc.1
%define       V_backup 20150113

#   package information
Name:         etcd
Summary:      High-Availability Distributed Key/Value Store
URL:          http://coreos.com/using-coreos/etcd/
Vendor:       CoreOS Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Network
License:      Apache
Version:      %{V_opkg}
Release:      20150113

#   list of sources
Source0:      https://github.com/coreos/etcd/archive/v%{V_dist}.tar.gz
Source1:      http://download.openpkg.org/components/versioned/etcd-backup/etcd-backup-%{V_backup}.tar.xz
Source2:      etcd.conf
Source3:      rc.etcd
Patch0:       etcd.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, go
PreReq:       OpenPKG, openpkg >= 20140101

%description
    EtcD is a highly-available key/value store for shared configuration
    and service discovery of a cluster, based on the RAFT consensus
    protocol to manage a highly-available replicated log. EtcD is
    usually used as the cluster manager for distributed applications.

%track
    prog etcd = {
        version   = %{V_dist}
        url       = https://github.com/coreos/etcd/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n etcd-%{V_dist}
    %setup -q -n etcd-%{V_dist} -T -D -a 1
    %patch -p0

%build
    #   build program
    %{l_bash} ./build

    #   build extra program
    (   cd etcd-backup
        export GOPATH=`pwd`/gopath
        go build -x
    ) || exit $?

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/etcd \
        $RPM_BUILD_ROOT%{l_prefix}/var/etcd/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/etcd/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/etcd/data

    #   install program
    %{l_shtool} install -c -s -m 755 \
        bin/etcd bin/etcd-migrate bin/etcdctl etcd-backup/etcd-backup \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install default configutation
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE etcd.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/etcd/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.etcd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/etcd/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/etcd/*'

%files -f files

%clean

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} etcd status 2>/dev/null`
    [ ".$etcd_active" = .yes ] && %{l_rc} etcd restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} etcd stop 2>/dev/null
    rm -rf $RPM_INSTALL_PREFIX/var/etcd/log/*  >/dev/null 2>&1 || true
    rm -rf $RPM_INSTALL_PREFIX/var/etcd/run/*  >/dev/null 2>&1 || true
    rm -rf $RPM_INSTALL_PREFIX/var/etcd/data/* >/dev/null 2>&1 || true
    exit 0

