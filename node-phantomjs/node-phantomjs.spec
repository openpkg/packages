##
##  node-phantomjs.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg           1.9.17
%define       V_phantomjs      1.9.17
%define       V_phantomjs_snap 20150621

#   package information
Name:         node-phantomjs
Summary:      Node PhantomJS Bridge
URL:          https://www.npmjs.org/package/phantomjs
Vendor:       Dan Pupius
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_opkg}
Release:      20170117

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/node-phantomjs/node-phantomjs-%{V_phantomjs}-%{V_phantomjs_snap}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node, phantomjs

%description
    Node-PhantomJS is a module for Node.js to bridge to PhantomJS.

%track
    prog node-phantomjs = {
        version   = %{V_phantomjs}-%{V_phantomjs_snap}
        url       = http://download.openpkg.org/components/versioned/node-phantomjs/
        regex     = node-phantomjs-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    #   remove local (binary-incompatible) PhantomJS implementation copy
    rm -rf node_modules/phantomjs/lib/phantom
    rm -rf node_modules/phantomjs-server/node_modules/phantomjs/lib/phantom
    rm -rf node_modules/selenium-webdriver/docs
    find node_modules -name "test" -type d -print | xargs rm -rf

    #   remove files with spaces in name
    rm -rf node_modules/selenium-webdriver/node_modules/adm-zip/test

    #   hook in our global (binary-compatible) PhantomJS implementation
    %{l_shtool} subst \
        -e 's;phantom/bin/phantomjs;%{l_prefix}/bin/phantomjs;' \
        node_modules/phantomjs/lib/location.js
    %{l_shtool} subst \
        -e 's;phantomjs/bin/phantomjs;%{l_prefix}/bin/phantomjs;' \
        node_modules/phantomjs-server/lib/index.js

    #   remove unecessary files
    %{l_prefix}/bin/node-openpkg squeeze -n "default:safe"

%install
    #   create installation directory
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node_modules

    #   install module(s)
    cp -rp \
        node_modules/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node_modules/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

