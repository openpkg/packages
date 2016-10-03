##
##  http-server.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_http_server      0.9.0
%define       V_http_server_snap 20161003

#   package information
Name:         http-server
Summary:      Local HTTP Server for Development
URL:          https://github.com/indexzero/http-server
Vendor:       Charlie Robbins, Marak Squires
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Network
License:      MIT
Version:      %{V_http_server}
Release:      20161003

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/http-server/http-server-%{V_http_server}-%{V_http_server_snap}.tar.gz
Source1:      http-server.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, node, git

%description
    http-server is a simple, zero-configuration command-line http
    server. It is powerful enough for production usage, but it's simple
    and hackable enough to be used for testing, local development, and
    learning.

%track
    prog http-server = {
        version   = %{version}
        url       = https://github.com/indexzero/http-server/releases
        regex     = (__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    find . -name ".npmignore" -print | xargs rm -f
    find . -name ".travis.yml" -print | xargs rm -f
    find . -name "Readme*" -print | xargs rm -f
    find . -name "ReadMe*" -print | xargs rm -f
    find . -name "README*" -print | xargs rm -f
    find . -name "*LICENSE*" -print | xargs rm -f
    find . -name "CHANGELOG*" -print | xargs rm -f
    find . -name "test" -type d -print | xargs rm -rf
    find . -name "example" -type d -print | xargs rm -rf

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/http-server
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE http-server.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/http-server
    cp -rp \
        node_modules/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/http-server/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

