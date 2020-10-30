##
##  docker-compose.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2020 OpenPKG Project <http://openpkg.org/>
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
%define       V_docker_compose_base  1.27.4
%define       V_docker_compose_snap  20201030
%define       V_python               3.9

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
Release:      20201030

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/docker-compose/docker-compose-%{V_docker_compose_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, python, python-setup
PreReq:       OpenPKG, openpkg >= 20160101, python, docker

%description
    Docker Compose is a tool for defining and running multi-container
    Docker applications. With Docker Compose, you use a Compose file to
    configure your application's services. Then, using a single command,
    you create and start all the services from your configuration.

%track
    prog docker-compose = {
        version   = %{version}
        url       = https://github.com/docker/compose/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -n docker-compose

%build

%install
    #   install package
    export HOME=`pwd`
    %{l_prefix}/bin/python -m pip \
        install \
        --root=$RPM_BUILD_ROOT \
        --prefix=%{l_prefix}/lib/docker-compose \
        --isolated \
        --ignore-installed \
        --no-warn-script-location \
        *

    #   provide executable wrapper
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    (   echo "#!/bin/sh"
        echo "PATH=\"%{l_prefix}/bin:\$PATH\""
        echo "export PATH"
        echo "PYTHONPATH=\"%{l_prefix}/lib/docker-compose/lib/python%{V_python}/site-packages:%{l_prefix}/lib/python/site-packages\""
        echo "export PYTHONPATH"
        echo "exec %{l_prefix}/lib/docker-compose/bin/docker-compose \${1+\"\$@\"}"
    ) >$RPM_BUILD_ROOT%{l_prefix}/bin/docker-compose
    chmod a+x $RPM_BUILD_ROOT%{l_prefix}/bin/docker-compose

    #   remove problematic files
    rm -f "$RPM_BUILD_ROOT%{l_prefix}/lib/docker-compose/lib/python%{V_python}/site-packages/setuptools/script (dev).tmpl"
    rm -f "$RPM_BUILD_ROOT%{l_prefix}/lib/docker-compose/lib/python%{V_python}/site-packages/setuptools/command/launcher manifest.xml"

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

