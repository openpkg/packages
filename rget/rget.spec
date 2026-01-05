##
##  rget.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_rget_base 0.0.7
%define       V_rget_snap 20190807

#   package information
Name:         rget
Summary:      Secure Download Utility
URL:          https://github.com/merklecounty/rget/relea
Vendor:       Brandon Philips
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      %{V_rget_base}.%{V_rget_snap}
Release:      20190807

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/rget/rget-%{V_rget_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    rget(1) downloads URLs and verifies the contents against a publicly
    recorded cryptographic log. The public log gives users of rget
    a number of useful properties: Verifiability of a downloaded
    URL's contents being identical to what the rest of the world
    sees; Searchability of recorded content changes of a URL; and
    Notifications to any interested party about changes to the URLs
    contents.

%track
    prog rget:release = {
        version   = %{V_rget_base}
        url       = https://github.com/merklecounty/rget/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog rget:snapshot = {
        version   = %{V_rget_snap}
        url       = http://download.openpkg.org/components/versioned/rget/
        regex     = rget-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n rget

%build
    #   build program
    export GOPATH=`pwd`
    export GO111MODULE=on
    export GOFLAGS=-mod=vendor
    cd src/go.merklecounty.com/rget
    go build -v -o rget.exe rget/cmd/*.go

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/go.merklecounty.com/rget/rget.exe \
        $RPM_BUILD_ROOT%{l_prefix}/bin/rget

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

