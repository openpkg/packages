##
##  node-npm.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2011 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   package information
Name:         node-npm
Summary:      Node.js Package Manager (NPM)
URL:          http://npmjs.org/
Vendor:       Isaac Z. Schlueter
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      1.0.106
Release:      20111120

#   list of sources
Source0:      http://registry.npmjs.org/npm/-/npm-%{version}.tgz
Patch0:       node-npm.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, node, python
PreReq:       OpenPKG, openpkg >= 20100101, node

%description
    NPM is a package manager for Node.js. You can use it to install and
    publish your Node.js programs. It manages dependencies and does
    other cool stuff.

%track
    prog node-npm = {
        version   = %{version}
        url       = http://registry.npmjs.org/npm/latest
        regex     = npm-(\d+\.\d+\.\d+)\.tgz
    }

%prep
    %setup -q -c
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;/usr/bin/env node;%{l_prefix}/bin/node;g' \
        package/cli.js \
        package/bin/npm-cli.js \
        package/scripts/index-build.js \
        package/test/disabled/package-config/test.js \
        package/node_modules/semver/bin/semver \
        package/node_modules/which/bin/which \
        package/node_modules/nopt/bin/nopt.js \
        package/node_modules/nopt/examples/my-program.js

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}
    ( cd package
      HOME=`pwd` \
      %{l_prefix}/bin/node cli.js \
          --prefix=$RPM_BUILD_ROOT%{l_prefix} \
          install npm -gf
    ) || exit $?
    %{l_shtool} subst \
        -e 's;/usr/bin/env node;%{l_prefix}/bin/node;g' \
        $RPM_BUILD_ROOT%{l_prefix}/bin/npm*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/man/man3
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

