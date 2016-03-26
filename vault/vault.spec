##
##  vault.spec -- OpenPKG RPM Package Specification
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
%define       V_vault_base 0.5.2
%define       V_vault_snap 20160326

#   package information
Name:         vault
Summary:      Security Manager
URL:          https://www.vaultproject.io/
Vendor:       Hashicorp
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Network
License:      MPL
Version:      %{V_vault_base}.%{V_vault_snap}
Release:      20160326

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/vault/vault-%{V_vault_snap}.tar.xz
Source1:      rc.vault
Source2:      vault.cfg

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, go
PreReq:       OpenPKG, openpkg >= 20140101

%description
    Vault is a tool for securely accessing secrets. A secret is
    anything that you want to tightly control access to, such as API
    keys, passwords, certificates, and more. Vault provides a unified
    interface to any secret, while providing tight access control and
    recording a detailed audit log.

%track
    prog vault:release = {
        version   = %{V_vault_base}
        url       = https://github.com/hashicorp/vault/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog vault:snapshot = {
        version   = %{V_vault_snap}
        url       = http://download.openpkg.org/components/versioned/vault/
        regex     = vault-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n vault

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/hashicorp/vault
    go build -x -o bin/vault main.go

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/vault \
        $RPM_BUILD_ROOT%{l_prefix}/var/vault/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/vault/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/vault/data

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/hashicorp/vault/bin/vault \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/vault

    #   install default configuration
    %{l_shtool} install -c -m 644 \
        %{SOURCE vault.cfg} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/vault/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.vault} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/vault/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/vault/*'

%files -f files

%clean

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} vault status 2>/dev/null`
    [ ".$vault_active" = .yes ] && %{l_rc} vault restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} vault stop 2>/dev/null
    rm -rf $RPM_INSTALL_PREFIX/var/vault/log/*  >/dev/null 2>&1 || true
    rm -rf $RPM_INSTALL_PREFIX/var/vault/run/*  >/dev/null 2>&1 || true
    rm -rf $RPM_INSTALL_PREFIX/var/vault/data/* >/dev/null 2>&1 || true
    exit 0

