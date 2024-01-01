##
##  kubectx.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg  0.9.5
%define       V_dist  20230715

#   package information
Name:         kubectx
Summary:      Kubernetes Context Switcher
URL:          https://github.com/ahmetb/kubectx
Vendor:       Google LLC
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Text
License:      Apache
Version:      %{V_opkg}.%{V_dist}
Release:      20230715

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/kubectx/kubectx-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    kubectx(1) is a tool for switching between Kubernetes
    contexts/namespaces/users.

%track
    prog kubectx:release = {
        version   = %{V_opkg}
        url       = https://github.com/ahmetb/kubectx/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog kubectx:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/kubectx/
        regex     = kubectx-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n kubectx

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/ahmetb/kubectx
    go build -v -o kubectx cmd/kubectx/*.go
    go build -v -o kubens  cmd/kubens/*.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/ahmetb/kubectx/kubectx \
        src/github.com/ahmetb/kubectx/kubens \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

