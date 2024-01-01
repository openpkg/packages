##
##  shfmt.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  3.4.3
%define       V_dist  20220220

#   package information
Name:         shfmt
Summary:      Bourne-(Again) Shell Parser/Formatter/Interpreter
URL:          http://mvdan.cc/sh
Vendor:       Daniel Martí
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Shell
License:      MIT
Version:      %{V_opkg}.%{V_dist}
Release:      20220220

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/shfmt/shfmt-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    A shell parser, formatter and interpreter. Supports POSIX Shell,
    Bash and mksh.

%track
    prog shfmt:release = {
        version   = %{V_opkg}
        url       = https://github.com/mvdan/sh/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog shfmt:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/shfmt/
        regex     = shfmt-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n shfmt

%build
    #   build program
    export GOPATH=`pwd`
    export GO111MODULE=on
    go get -v mvdan.cc/sh/v3/cmd/shfmt
    go get -v mvdan.cc/sh/v3/cmd/gosh

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        bin/shfmt $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        bin/gosh $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

