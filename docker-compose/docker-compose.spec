##
##  docker-compose.spec -- OpenPKG RPM Package Specification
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

#   package versions
%define       V_docker_compose_base  2.24.2
%define       V_docker_compose_snap  20240122

#   package information
Name:         docker-compose
Summary:      Docker Container Composition
URL:          https://docs.docker.com/compose/
Vendor:       Docker Inc.
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Filesystem
License:      Apache
Version:      %{V_docker_compose_base}.%{V_docker_compose_snap}
Release:      20240122

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/docker-compose/docker-compose-%{V_docker_compose_snap}.tar.xz
Source1:      docker-compose.1
Patch0:       docker-compose.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101, docker

%description
    Docker Compose is a tool for defining and running multi-container
    Docker applications. With Docker Compose, you use a Compose file to
    configure your application's services. Then, using a single command,
    you create and start all the services from your configuration.

%track
    prog docker-compose = {
        version   = %{V_docker_compose_base}
        url       = https://github.com/docker/compose/releases
        regex     = tree/v(\d+\.\d+\.\d+)
    }

%prep
    %setup -q -n docker-compose
    %patch -p0
    chmod -R a+rw .

%build
    #   build package
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/docker/compose
    go build -v -o docker-compose -ldflags "-X 'github.com/docker/compose/v2/internal.Version=000000'" ./cmd
    cd $GOPATH/src/github.com/docker/compose-switch
    go build -v -o compose-switch .

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/docker/cli-plugins

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/docker/compose-switch/compose-switch \
        $RPM_BUILD_ROOT%{l_prefix}/bin/docker-compose
    %{l_shtool} install -c -s -m 755 \
        src/github.com/docker/compose/docker-compose \
        $RPM_BUILD_ROOT%{l_prefix}/lib/docker/cli-plugins/

    #   install manual page
    %{l_shtool} install -c -m 644 \
        %{SOURCE docker-compose.1} \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

