##
##  kompose.spec -- OpenPKG RPM Package Specification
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
%define       V_kompose_base 1.21.0
%define       V_kompose_snap 20200520

#   package information
Name:         kompose
Summary:      Docker-Compose to Kubernetes Conversion Tool
URL:          http://kompose.io/
Vendor:       Google, Cloud Native Computing Foundation
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      %{V_kompose_base}.%{V_kompose_snap}
Release:      20200520

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/kompose/kompose-%{V_kompose_snap}.tar.xz
Patch0:       kompose.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    kompose(1) is a tool to help users familiar with docker-compose(1)
    move to Kubernetes. It takes a Docker Compose file and translates it
    into Kubernetes resources.

%track
    prog kompose:release = {
        version   = %{V_kompose_base}
        url       = https://github.com/kubernetes/kompose/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog kompose:snapshot = {
        version   = %{V_kompose_snap}
        url       = http://download.openpkg.org/components/versioned/kompose/
        regex     = kompose-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n kompose
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/kubernetes/kompose
    go build \
        -v \
        -ldflags="-X github.com/kubernetes/kompose/pkg/version.GITCOMMIT=000000" \
        -o kompose \
        main.go

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/kubernetes/kompose/kompose \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

