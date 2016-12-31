##
##  otto.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  0.2.0
%define       V_dist  20160415

#   package information
Name:         otto
Summary:      Development and Deployment Tool
URL:          https://ottoproject.io/
Vendor:       Hashicorp
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Building
License:      MPL/2.0
Version:      %{V_opkg}
Release:      20160415

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/otto/otto-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go, go-bindata
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Otto knows how to develop and deploy any application on any
    cloud platform, all controlled with a single consistent workflow
    to maximize the productivity of you and your team. Otto is the
    successor to Vagrant.

%track
    prog otto:release = {
        version   = %{V_opkg}
        url       = https://github.com/hashicorp/otto/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog otto:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/otto/
        regex     = otto-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n otto

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/hashicorp/otto
    rm -f config_windows.go
    for dir in `grep -r go:generate builtin helper | sed -e 's;/[^/]*://.*;;' | sort -u`; do
        ( cd $dir && go generate -x ) || exit $?
    done
    go build -x -o otto.exe *.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/hashicorp/otto/otto.exe \
        $RPM_BUILD_ROOT%{l_prefix}/bin/otto

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

