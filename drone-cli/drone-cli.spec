##
##  drone-cli.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  1.2.0
%define       V_dist  20191026

#   package information
Name:         drone-cli
Summary:      Continuous Integration (CI) Service: Command-Line Interface (CLI)
URL:          https://drone.io/
Vendor:       Drone.IO Inc.
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      %{V_opkg}.%{V_dist}
Release:      20191026

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/drone/drone-cli-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Drone is a Continuous Delivery system built on Docker container
    technology. Drone uses a simple YAML configuration file, a superset
    of docker-compose(1), to define and execute Pipelines inside Docker
    containers. This is the Command-Line Interface (CLI) component.

%track
    prog drone-cli:release = {
        version   = %{V_opkg}
        url       = https://github.com/drone/drone-cli/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog drone-cli:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/drone/
        regex     = drone-cli-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n drone-cli

%build
    #   build program
    export GOPATH=`pwd`
    rm -rf $GOPATH/src/github.com/docker/distribution/vendor/github.com/opencontainers/go-digest
    go build -v -o drone $GOPATH/src/github.com/drone/drone-cli/drone/main.go

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        drone $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

