##
##  kubeless.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  1.0.8
%define       V_dist  20210228

#   package information
Name:         kubeless
Summary:      Serverless Framework for Kubernetes (CLI)
URL:          https://kubeless.io/
Vendor:       Bitnami
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      Apache
Version:      %{V_opkg}.%{V_dist}
Release:      20210228

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/kubeless/kubeless-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Kubeless is a Kubernetes-native serverless framework that lets
    you deploy small bits of code without having to worry about the
    underlying infrastructure plumbing. It leverages Kubernetes
    Custom Resource Definitions to be able to create functions as
    custom Kubernetes resources. Kubeless then runs an in-cluster
    controller that watches these custom resources and launches runtimes
    on-demand. The controller dynamically injects the functions code
    into the runtimes and make them available over HTTP or via a PubSub
    mechanism.

%track
    prog kubeless:release = {
        version   = %{V_opkg}
        url       = https://github.com/kubeless/kubeless/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog kubeless:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/kubeless/
        regex     = kubeless-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n kubeless

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/kubeless/kubeless
    go build -v -o kubeless cmd/kubeless/*.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/kubeless/kubeless/kubeless \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

