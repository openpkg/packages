##
##  draft.spec -- OpenPKG RPM Package Specification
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
%define       V_draft_base 0.16.0
%define       V_draft_snap 20200313

#   package information
Name:         draft
Summary:      Kubernetes Packaging Utility
URL:          https://draft.sh/
Vendor:       Microsoft Corporation
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      %{V_draft_base}.%{V_draft_snap}
Release:      20200313

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/draft/draft-%{V_draft_snap}.tar.xz
Patch0:       draft.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Draft makes it easier for developers to build applications that
    run on Kubernetes by doing two main things: The "draft create"
    command gives developers the artifacts they need to build and run
    their applications in Kubernetes; The "draft up" command builds the
    container image for an application and deploys it to Kubernetes.
    Draft targets the "inner loop" of a developer's workflow: as they
    hack on code, but before code is committed to version control.

%track
    prog draft:release = {
        version   = %{V_draft_base}
        url       = https://github.com/Azure/draft/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog draft:snapshot = {
        version   = %{V_draft_snap}
        url       = http://download.openpkg.org/components/versioned/draft/
        regex     = draft-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n draft
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/Azure/draft
    %{l_make} %{l_mflags} build SHELL=%{l_bash}

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/Azure/draft/bin/draft \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

