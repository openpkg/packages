##
##  gh.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2025 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg  2.83.2
%define       V_dist  20251212

#   package information
Name:         gh
Summary:      Github Command-Line Interface (CLI)
URL:          https://cli.github.com/
Vendor:       Github Inc.
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Development
License:      MIT
Version:      %{V_opkg}.%{V_dist}
Release:      20251212

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/gh/gh-%{V_dist}.tar.xz
Patch0:       gh.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    gh(1) is the official GitHub command line client. It brings pull
    requests, issues, and other GitHub concepts to the terminal next to
    where you are already working with git(1) and your code.

%track
    prog gh:release = {
        version   = %{V_opkg}
        url       = https://github.com/cli/cli/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog gh:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/gh/
        regex     = gh-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n gh
    chmod -R a+rx .
    chmod -R u+w .
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/cli/cli
    %{l_make} %{l_mflags} bin/gh

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/cli/cli/bin/gh \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

