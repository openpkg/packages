##
##  docker-gen.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  0.7.3
%define       V_dist  20171108

#   package information
Name:         docker-gen
Summary:      Generate Configurations from Docker API Information
URL:          https://github.com/jwilder/docker-gen
Vendor:       Jason Wilder
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Filesystem
License:      MIT
Version:      %{V_opkg}.%{V_dist}
Release:      20171108

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/docker-gen/docker-gen-%{V_dist}.tar.xz
Patch0:       docker-gen.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    docker-gen(8) is a file generator that renders templates using
    Docker API container meta-data.

%track
    prog docker-gen:release = {
        version   = %{V_opkg}
        url       = https://github.com/jwilder/docker-gen/releases
        regex     = (__VER__)\.tar\.gz
    }
    prog docker-gen:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/docker-gen/
        regex     = docker-gen-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n docker-gen
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    go build -x -o docker-gen src/github.com/jwilder/docker-gen/cmd/docker-gen/main.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin
    %{l_shtool} install -c -s -m 755 \
        docker-gen $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

