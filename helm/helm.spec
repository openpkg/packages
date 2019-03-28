##
##  helm.spec -- OpenPKG RPM Package Specification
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
%define       V_helm_base 2.13.1
%define       V_helm_snap 20190328

#   package information
Name:         helm
Summary:      Kubernetes Package Manager
URL:          https://helm.sh/
Vendor:       Helm Authors
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      %{V_helm_base}.%{V_helm_snap}
Release:      20190328

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/helm/helm-%{V_helm_snap}.tar.xz
Patch0:       helm.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Helm is a package manager for Kubernetes charts. Charts are packages
    of pre-configured Kubernetes resources.

%track
    prog helm:release = {
        version   = %{V_helm_base}
        url       = https://github.com/helm/helm/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog helm:snapshot = {
        version   = %{V_helm_snap}
        url       = http://download.openpkg.org/components/versioned/helm/
        regex     = helm-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n helm
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    cd src/k8s.io/helm
    %{l_make} %{l_mflags} build

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/k8s.io/helm/bin/helm \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        src/k8s.io/helm/bin/rudder \
        src/k8s.io/helm/bin/tiller \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

