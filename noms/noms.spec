##
##  noms.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  7.4
%define       V_dist  20190710

#   package information
Name:         noms
Summary:      Versioned, Forkable, Syncable Database
URL:          https://github.com/attic-labs/noms
Vendor:       Attic Labs
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      Apache
Version:      %{V_opkg}.%{V_dist}
Release:      20190710

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/noms/noms-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Noms is a decentralized database philosophically descendant from
    the Git version control system. Like Git, Noms is: Versioned: By
    default, all previous versions of the database are retained. You
    can trivially track how the database evolved to its current state,
    easily and efficiently compare any two versions, or even rewind and
    branch from any previous version; Synchronizable: Instances of a
    single Noms database can be disconnected from each other for any
    amount of time, then later reconcile their changes efficiently and
    correctly.

%track
    prog noms:release = {
        version   = %{V_opkg}
        url       = https://github.com/attic-labs/noms/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog noms:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/noms/
        regex     = noms-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n noms

%build
    #   build program
    export GOPATH=`pwd`
    go build -v -o noms src/github.com/attic-labs/noms/cmd/noms/*.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        noms $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

