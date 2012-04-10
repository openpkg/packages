##
##  uglifyjs.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2012 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_version 1.2.6
%define       V_hash    b969f45

#   package information
Name:         uglifyjs
Summary:      JavaScript Parser/Compressor/Beautifier
URL:          https://github.com/mishoo/UglifyJS
Vendor:       Mihai Bazon
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Languages
License:      BSD
Version:      %{V_version}
Release:      20120410

#   list of sources
Source0:      https://download.github.com/mishoo-UglifyJS-v%{V_version}-0-g%{V_hash}.zip

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, w3m
PreReq:       OpenPKG, openpkg >= 20100101, node

%description
    UglifyJS is a JavaScript parser/compressor/beautifier running on the
    NodeJS engine.

%track
    prog uglifyjs = {
        version   = %{version}
        url       = https://github.com/mishoo/UglifyJS/archives/master
        regex     = mishoo-UglifyJS-v(__VER__)\.zip
    }

%prep
    %setup -q -n mishoo-UglifyJS-%{V_hash}

%build
   HOME=`pwd` w3m -dump README.html >uglifyjs.1

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/uglifyjs \
        $RPM_BUILD_ROOT%{l_prefix}/man/cat1
    %{l_shtool} install -c -m 755 \
        -e 's;#! /usr/bin/env node;#!%{l_prefix}/bin/node;' \
        -e 's;require("uglify-js");require("%{l_prefix}/lib/uglifyjs/uglify-js");' \
        bin/uglifyjs $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        -e 's;require("./lib/;require("%{l_prefix}/lib/uglifyjs/;g' \
        uglify-js.js $RPM_BUILD_ROOT%{l_prefix}/lib/uglifyjs/
    %{l_shtool} install -c -m 644 \
        lib/*.js $RPM_BUILD_ROOT%{l_prefix}/lib/uglifyjs/
    %{l_shtool} install -c -m 644 \
        uglifyjs.1 $RPM_BUILD_ROOT%{l_prefix}/man/cat1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

