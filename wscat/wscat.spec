##
##  wscat.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_wscat      1.0.1
%define       V_wscat_snap 20151115

#   package information
Name:         wscat
Summary:      WebSocket Command-Line Interface (CLI)
URL:          https://github.com/websockets/wscat
Vendor:       Einar Otto Stangvik
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MIT
Version:      %{V_wscat}
Release:      20151115

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/wscat/wscat-%{V_wscat}-%{V_wscat_snap}.tar.gz
Source1:      wscat.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101
PreReq:       OpenPKG, openpkg >= 20140101, node

%description
    This is a Command-Line Interface (CLI) for the WebSockets protocol.
    It supports both Client and Server roles.

%track
    prog wscat = {
        version   = %{version}
        url       = https://github.com/websockets/wscat/releases
        regex     = (\d+\.\d+\.\d+)
    }

%prep
    %setup -q -c

%build
    #   remove unnecessary files
    find . -name ".npmignore" -type f -print | xargs rm -f
    find . -name ".travis.yml" -type f -print | xargs rm -f
    find . -name ".npmrc" -type f -print | xargs rm -f
    find . -name ".eslintrc" -type f -print | xargs rm -f
    find . -name ".jshintrc" -type f -print | xargs rm -f
    find . -name "Makefile" -type f -print | xargs rm -f
    find . -name "README*" -type f -print | xargs rm -f
    find . -name "readme*" -type f -print | xargs rm -f
    find . -name "LICENCE*" -type f -print | xargs rm -f
    find . -name "LICENSE*" -type f -print | xargs rm -f
    find . -name "AUTHORS" -type f -print | xargs rm -f
    find . -name "CONTRIB*" -type f -print | xargs rm -f
    find . -name "CHANGELOG*" -type f -print | xargs rm -f
    find . -name "test*" -type d -print | xargs rm -rf
    find . -name "example*" -type d -print | xargs rm -rf
    find . -name "script*" -type d -print | xargs rm -rf
    find . -name "doc" -type d -print | xargs rm -rf

    #   rebuild native Node modules
    (   cd node_modules/wscat/node_modules/ws/node_modules/utf-8-validate
        npm-node-gyp clean
        npm-node-gyp rebuild
    ) || exit $?
    (   cd node_modules/wscat/node_modules/ws/node_modules/bufferutil
        npm-node-gyp clean
        npm-node-gyp rebuild
    ) || exit $?

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/wscat
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE wscat.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/wscat
    cp -rp \
        node_modules/wscat/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/wscat/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

