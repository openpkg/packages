##
##  etcdtool.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2019 OpenPKG Project <http://openpkg.org/>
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
%define       V_etcdtool      3.3.2
%define       V_etcdtool_snap 20190720

#   package information
Name:         etcdtool
Summary:      Import/Export JSON/YAML/TOML to/from EtcD
URL:          https://github.com/mickep76/etcdtool
Vendor:       Michael Persson
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      Apache
Version:      %{V_etcdtool}
Release:      20190720

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/etcdtool/etcdtool-%{V_etcdtool_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go, gb
PreReq:       OpenPKG, openpkg >= 20160101

%description
    EtcDTool is to export/import/edit an EtcD directory as
    JSON/YAML/TOML and validate the directory using JSON schema. Its
    use cases are: backup/restore in a format which is not database or
    version specific; migration of data from production to testing;
    store configuration in Git and use import to populate etcd; and
    validate directory entries using JSON schema.

%track
    prog etcdtool:release = {
        version   = %{V_etcdtool}
        url       = https://github.com/mickep76/etcdtool/releases
        regex     = (__VER__)\.tar\.gz
    }
    prog etcdtool:snapshot = {
        version   = %{V_etcdtool_snap}
        url       = http://download.openpkg.org/components/versioned/etcdtool/
        regex     = etcdtool-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n etcdtool

%build
    export GOPATH=`pwd`
    (   cd src/github.com/mickep76/etcdtool
        gb build
    ) || exit $?

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/mickep76/etcdtool/bin/etcdtool \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

