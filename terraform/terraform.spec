##
##  terraform.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg  0.10.7
%define       V_dist  20171003

#   package information
Name:         terraform
Summary:      Building, Changing and Combining Infrastructure
URL:          https://terraform.io/
Vendor:       Hashicorp
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Filesystem
License:      MPL/2.0
Version:      %{V_opkg}.%{V_dist}
Release:      20171003

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/terraform/terraform-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Terraform is a tool for building, changing, and versioning
    infrastructure safely and efficiently. Terraform can manage existing
    and popular service providers as well as custom in-house solutions.

%track
    prog terraform:base = {
        version   = %{V_opkg}
        url       = https://github.com/hashicorp/terraform/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }
    prog terraform:dist = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/terraform/
        regex     = terraform-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n terraform

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/hashicorp/terraform
    rm -f config_windows.go signal_windows.go config_test.go
    go build -x -o terraform.exe *.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/hashicorp/terraform/terraform.exe \
        $RPM_BUILD_ROOT%{l_prefix}/bin/terraform

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

