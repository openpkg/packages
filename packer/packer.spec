##
##  packer.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2022 OpenPKG Project <http://openpkg.org/>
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
%define       V_packer_base 1.8.1
%define       V_packer_snap 20220528

#   package information
Name:         packer
Summary:      Machine Image Creation Tool
URL:          http://www.packer.io/
Vendor:       Mitchell Hashimoto
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Filesystem
License:      MPL
Version:      %{V_packer_base}.%{V_packer_snap}
Release:      20220528

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/packer/packer-%{V_packer_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Packer is a tool for creating identical machine images for multiple
    platforms from a single source configuration. A machine image is a
    single static unit that contains a pre-configured operating system
    and installed software which is used to quickly create new running
    machines.

%track
    prog packer:release = {
        version   = %{V_packer_base}
        url       = https://github.com/hashicorp/packer/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog packer:snapshot = {
        version   = %{V_packer_snap}
        url       = http://download.openpkg.org/components/versioned/packer/
        regex     = packer-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n packer

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/hashicorp/packer
    go build -v -o bin/packer

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/hashicorp/packer/bin/packer \
        $RPM_BUILD_ROOT%{l_prefix}/bin/packer

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

