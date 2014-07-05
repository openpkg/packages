##
##  etcd.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2014 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         etcd
Summary:      High-Availability Distributed Key/Value Store
URL:          http://coreos.com/using-coreos/etcd/
Vendor:       CoreOS Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Network
License:      Apache
Version:      0.4.4
Release:      20140705

#   list of sources
Source0:      https://github.com/coreos/etcd/archive/v%{version}.tar.gz
Source1:      etcd.conf
Source2:      rc.etcd

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20120101, go
PreReq:       OpenPKG, openpkg >= 20120101

%description
    etcd is a highly-available key/value store for shared configuration
    and service discovery, based on the Raft consensus protocol to
    manage a highly-available replicated log.

%track
    prog etcd = {
        version   = %{version}
        url       = https://github.com/coreos/etcd/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    %{l_shtool} subst \
        -e 's;/etc/etcd/etcd.conf;%{l_prefix}/etc/etcd/etcd.conf;' \
        config/config.go
    ./build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/etcd \
        $RPM_BUILD_ROOT%{l_prefix}/var/etcd/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/etcd/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/etcd/data
    %{l_shtool} install -c -s -m 755 \
        bin/etcd $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE etcd.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/etcd/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.etcd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/etcd/*'

%files -f files

%clean

