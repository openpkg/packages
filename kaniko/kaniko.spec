##
##  kaniko.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg  20200106
%define       V_dist  20200106

#   package information
Name:         kaniko
Summary:      Docker Build Tool
URL:          https://github.com/GoogleContainerTools/kaniko
Vendor:       Google
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Filesystem
License:      Apache
Version:      %{V_opkg}
Release:      20200106

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/kaniko/kaniko-%{V_dist}.tar.xz
Patch0:       kaniko.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Kaniko is a tool to build container images from a Dockerfile, inside
    a container. Kaniko doesn't depend on a Docker daemon and executes
    each command within a Dockerfile completely in userspace. This
    enables building container images in environments that can't easily
    or securely run a Docker daemon.

%track
    prog kaniko = {
        version   = %{version}
        url       = http://download.openpkg.org/components/versioned/kaniko/
        regex     = kaniko-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n kaniko
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/GoogleContainerTools/kaniko
    %{l_make} %{l_mflags} SHELL=%{l_bash}

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/GoogleContainerTools/kaniko/out/executor \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

