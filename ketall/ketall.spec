##
##  ketall.spec -- OpenPKG RPM Package Specification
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
%define       V_ketall_base 1.3.8
%define       V_ketall_snap 20210828

#   package information
Name:         ketall
Summary:      Kubernetes Resource Fetching Utility
URL:          https://github.com/corneliusweig/ketall
Vendor:       Cornelius Weig
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      Apache
Version:      %{V_ketall_base}.%{V_ketall_snap}
Release:      20210828

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/ketall/ketall-%{V_ketall_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Ketall gets really all API resources on a Kubernetes cluster.

%track
    prog ketall:release = {
        version   = %{V_ketall_base}
        url       = https://github.com/corneliusweig/ketall/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog ketall:snapshot = {
        version   = %{V_ketall_snap}
        url       = http://download.openpkg.org/components/versioned/ketall/
        regex     = ketall-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n ketall

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/corneliusweig/ketall
    go build -v -o ketall main.go

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/corneliusweig/ketall/ketall \
        $RPM_BUILD_ROOT%{l_prefix}/bin/ketall

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

