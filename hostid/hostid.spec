##
##  hostid.spec -- OpenPKG RPM Package Specification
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
%define       V_hostid      1.0.3
%define       V_hostid_snap 20170101

#   package information
Name:         hostid
Summary:      Determine UUID of Host
URL:          https://github.com/rse/hostid
Vendor:       Ralf S. Engelschall
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        System
License:      MIT
Version:      %{V_hostid}
Release:      20170101

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/hostid/hostid-%{V_hostid}-%{V_hostid_snap}.tar.gz
Source1:      hostid.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    This is a small Command-Line Interface (CLI) for determining the
    UUIDv5 of the underlying host via either its IEEE MAC address or a
    platform fingerprint.

%track
    prog hostid = {
        version   = %{V_hostid}-%{V_hostid_snap}
        url       = http://download.openpkg.org/components/versioned/hostid/
        regex     = hostid-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    find . -name ".npmignore" -print | xargs rm -f
    find . -name ".travis.yml" -print | xargs rm -f
    find . -name "Makefile" -print | xargs rm -f
    find . -name "History*" -print | xargs rm -f
    find . -name "Readme*" -print | xargs rm -f
    find . -name "ReadMe*" -print | xargs rm -f
    find . -name "README*" -print | xargs rm -f
    find . -name "*LICENSE*" -print | xargs rm -f
    find . -name "CHANGELOG*" -print | xargs rm -f
    find . -name "GNU*" -print | xargs rm -f
    find . -name "CNAME*" -print | xargs rm -f
    find . -name "test" -type d -print | xargs rm -rf
    find . -name "bower.json" -print | xargs rm -rf
    find . -name "jshint.json" -print | xargs rm -rf
    find . -name "eslint.json" -print | xargs rm -rf
    find . -name "Gruntfile.js" -print | xargs rm -rf

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/hostid
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE hostid.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/hostid
    cp -rp \
        node_modules/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/hostid/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

