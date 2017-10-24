##
##  consul-file.spec -- OpenPKG RPM Package Specification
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
%define       V_consul_file_base 0.1.1
%define       V_consul_file_snap 20171024

#   package information
Name:         consul-file
Summary:      File Storage Utility for Consul Discovery Service
URL:          https://github.com/foostan/fileconsul
Vendor:       Kosuke Adachi
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MIT
Version:      %{V_consul_file_base}.%{V_consul_file_snap}
Release:      20171024

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/consul/consul-file-%{V_consul_file_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101, consul

%description
    This is a companion utility to Consul, a service discovery and
    configuration service. It pushes/pulls files to/from a Consul
    instance.

%track
    prog consul-file:release = {
        version   = %{V_consul_file_base}
        url       = https://github.com/foostan/fileconsul/releases
        regex     = (__VER__)\.tar\.gz
    }
    prog consul-file:snapshot = {
        version   = %{V_consul_file_snap}
        url       = http://download.openpkg.org/components/versioned/consul/
        regex     = consul-file-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n consul-file

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/foostan/fileconsul
    go build -x -o bin/consul-file

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/foostan/fileconsul/bin/consul-file \
        $RPM_BUILD_ROOT%{l_prefix}/bin/consul-file

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

