##
##  fq.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2026 OpenPKG Project <http://openpkg.org/>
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

#   package information
%define       V_fq_base  0.16.0
%define       V_fq_snap  20251208

#   package information
Name:         fq
Summary:      Binary File Query Tool
URL:          https://github.com/wader/fq
Vendor:       Mattias Wadman
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Text
License:      MIT
Version:      %{V_fq_base}.%{V_fq_snap}
Release:      20251208

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/fq/fq-%{V_fq_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    fq(1) is a tool, language and decoder for working with binary data.
    It aims to be jq(1), hexdump(1), dd(1) and gdb(1) for files combined
    into one.

%track
    prog fq:base = {
        version   = %{V_fq_base}
        url       = https://github.com/wader/fq/releases
        regex     = tree/v(\d+\.\d+\.\d+)
    }
    prog fq:snap = {
        version   = %{V_fq_snap}
        url       = http://download.openpkg.org/components/versioned/fq/
        regex     = fq-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n fq

%build
    #   build program
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/wader/fq
    go build -v -o fq .

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/wader/fq/fq \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

