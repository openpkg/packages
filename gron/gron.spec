##
##  gron.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  0.7.1
%define       V_dist  20220606

#   package information
Name:         gron
Summary:      Flatten/Unflatten JSON
URL:          https://github.com/tomnomnom/gron/
Vendor:       Tom Hudson
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Text
License:      MIT
Version:      %{V_opkg}.%{V_dist}
Release:      20220606

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/gron/gron-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Gron transforms JSON into discrete assignments to make it easier to
    grep(1) for what you want and see the absolute path to it. It eases
    the exploration of APIs that return large blobs of JSON but have
    terrible documentation. Gron can both flatten and unflatten JSON.

%track
    prog gron:release = {
        version   = %{V_opkg}
        url       = https://github.com/tomnomnom/gron/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog gron:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/gron/
        regex     = gron-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n gron

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/tomnomnom/gron/
    go build -v -o gron *.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/tomnomnom/gron/gron \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

