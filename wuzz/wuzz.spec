##
##  wuzz.spec -- OpenPKG RPM Package Specification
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
%define       V_wuzz_base 20170205
%define       V_wuzz_snap 20170205

#   package information
Name:         wuzz
Summary:      HTTP Interactive Inspection
URL:          https://github.com/asciimoo/wuzz
Vendor:       Adam Tauber
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      AGPL
Version:      %{V_wuzz_base}.%{V_wuzz_snap}
Release:      20170205

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/wuzz/wuzz-%{V_wuzz_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Wuzz is an interactive CLI tool for HTTP inspection. Wuzz command
    line arguments are similar to cURL's arguments, so it can be used to
    inspect/modify requests copied from the browser's network inspector
    with the "copy as cURL" feature.

%track
    prog wuzz:release = {
        version   = %{V_wuzz_base}
        url       = https://github.com/asciimoo/wuzz/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog wuzz:snapshot = {
        version   = %{V_wuzz_snap}
        url       = http://download.openpkg.org/components/versioned/wuzz/
        regex     = wuzz-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n wuzz

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/asciimoo/wuzz
    go build -x -o wuzz

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/asciimoo/wuzz/wuzz \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

