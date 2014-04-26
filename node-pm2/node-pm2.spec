##
##  node-pm2.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2014 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_pm2      0.8.1
%define       V_pm2_snap 20140426

#   package information
Name:         node-pm2
Summary:      Node Process Manager
URL:          https://github.com/Unitech/pm2
Vendor:       UnitTech
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Languages
License:      MIT
Version:      %{V_pm2}
Release:      20140426

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/node-pm2/node-pm2-%{V_pm2}-%{V_pm2_snap}.tar.gz
Source1:      node-pm2.sh
Patch0:       node-pm2.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20120101
PreReq:       OpenPKG, openpkg >= 20120101, node

%description
    PM2 is the next generation CLI process manager for Node.js with
    native clusterization.

%track
    prog node-pm2 = {
        version   = %{V_pm2}-%{V_pm2_snap}
        url       = http://download.openpkg.org/components/versioned/node-pm2/
        regex     = node-pm2-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %patch -p0

%build
    (   cd node_modules/pm2/node_modules/usage
        export HOME=%{l_tmpdir}
        npm run-script install
    ) || exit $?
    rm -rf \
        node_modules/pm2/node_modules/coffee-script/node_modules/mkdirp/test \
        node_modules/pm2/node_modules/cron/tests \
        node_modules/pm2/node_modules/usage/test \
        node_modules/pm2/node_modules/usage/examples \
        node_modules/pm2/node_modules/usage/src \
        node_modules/pm2/node_modules/usage/.[a-z]* \
        node_modules/pm2/node_modules/cli-table/test \
        node_modules/pm2/node_modules/chokidar/node_modules/recursive-readdir/test \
        node_modules/pm2/examples \
        node_modules/pm2/test
    find . -name ".npmignore" -print | xargs rm -f
    find . -name ".travis.yml" -print | xargs rm -f

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node-pm2
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE node-pm2.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/pm2
    %{l_shtool} install -c -m 644 \
        node_modules/pm2/man/pm2.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    cp -rp \
        node_modules/pm2/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node-pm2/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

