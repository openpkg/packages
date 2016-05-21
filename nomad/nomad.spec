##
##  nomad.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  0.3.2
%define       V_dist  20160520

#   package information
Name:         nomad
Summary:      Distributed, Highly Available, Datacenter-Aware Scheduler
URL:          https://nomadproject.io/
Vendor:       Hashicorp
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Process
License:      MPL/2.0
Version:      %{V_opkg}
Release:      20160521

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/nomad/nomad-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, go
PreReq:       OpenPKG, openpkg >= 20140101

%description
    Nomad is a cluster manager, designed for both long lived services
    and short lived batch processing workloads. Developers use a
    declarative job specification to submit work, and Nomad ensures
    constraints are satisfied and resource utilization is optimized by
    efficient task packing. Nomad supports all major operating systems
    and virtualized, containerized, or standalone applications.

%track
    prog nomad:release = {
        version   = %{V_opkg}
        url       = https://github.com/hashicorp/nomad/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog nomad:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/nomad/
        regex     = nomad-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n nomad

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/hashicorp/nomad
    rm -f client/fingerprint/network_windows.go
    rm -f client/fingerprint/network_test.go
    go build -x -o nomad.exe *.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/hashicorp/nomad/nomad.exe \
        $RPM_BUILD_ROOT%{l_prefix}/bin/nomad

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

