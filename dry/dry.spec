##
##  dry.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  0.9b7
%define       V_dist  20200216

#   package information
Name:         dry
Summary:      Docker Terminal Manager
URL:          http://moncho.github.io/dry/
Vendor:       Moncho
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Terminal
License:      MIT
Version:      %{V_opkg}.%{V_dist}
Release:      20200216

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/dry/dry-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Dry is a terminal application to manage Docker and Docker Swarm. It
    shows information about Containers, Images and Networks, and, if
    running a Swarm cluster, it shows information about Nodes, Service,
    Stacks and the rest of Swarm constructs. It can be used with both
    local or remote Docker daemons.

%track
    prog dry:release = {
        version   = %{V_opkg}
        url       = https://github.com/moncho/dry/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog dry:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/dry/
        regex     = dry-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n dry

%build
    #   build program
    export GOPATH=`pwd`
    chmod -R a+rw .
    go build -v -o dry src/github.com/moncho/dry/main.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        dry $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

