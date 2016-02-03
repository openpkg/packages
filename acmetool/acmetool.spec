##
##  acmetool.spec -- OpenPKG RPM Package Specification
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

#   package information
%define       V_acmetool_base  20160203
%define       V_acmetool_snap  20160203

#   package information
Name:         acmetool
Summary:      ACME Client Utility
URL:          https://github.com/hlandau/acme
Vendor:       Hugo Landau
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Cryptography
License:      MIT
Version:      %{V_acmetool_base}
Release:      20160203

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/acmetool/acmetool-%{V_acmetool_snap}.tar.xz
Source1:      acmetool-apache.conf

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, go
PreReq:       OpenPKG, openpkg >= 20140101

%description
    ACMETool is an easy-to-use command line tool for automatically
    acquiring certificates from ACME servers (such as Let's Encrypt).
    Designed to flexibly integrate into your webserver setup to enable
    automatic verification. Unlike the official Let's Encrypt client,
    this doesn't modify your web server configuration.

%track
    prog acmetool = {
        version   = %{V_acmetool_snap}
        url       = http://download.openpkg.org/components/versioned/acmetool/
        regex     = acmetool-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n acmetool

%build
    #   build program
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/hlandau/acme
    go build -x \
        -ldflags "-X github.com/hlandau/acme/hooks.DefaultPath=%{l_prefix}/var/acmetool/hook \
                  -X github.com/hlandau/acme/storage.RecommendedPath=%{l_prefix}/var/acmetool/data \
                  -X github.com/hlandau/degoutils/buildinfo.RawBuildInfo=XX" \
        -o acmetool \
        cmd/acmetool/main.go \
        cmd/acmetool/quickstart-nlinux.go \
        cmd/acmetool/quickstart.go \
        cmd/acmetool/le-import.go

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/acmetool \
        $RPM_BUILD_ROOT%{l_prefix}/var/acmetool/hook \
        $RPM_BUILD_ROOT%{l_prefix}/var/acmetool/data

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/hlandau/acme/acmetool \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   install Apache config
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE acmetool-apache.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/acmetool/data' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/acmetool/hook'

%files -f files

%clean

