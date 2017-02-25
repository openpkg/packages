##
##  node-git.spec -- OpenPKG RPM Package Specification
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
%define       V_nodegit      0.12.2
%define       V_nodegit_snap 20160426

#   package information
Name:         node-git
Summary:      Node Bindings to LibGit2
URL:          http://www.nodegit.org/
Vendor:       Tim Branyen
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        SCM
License:      MIT
Version:      %{V_nodegit}
Release:      20160426

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/node-git/node-git-%{V_nodegit}-%{V_nodegit_snap}.tar.xz
Patch0:       node-git.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes, npm
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  node, libgit2
PreReq:       node, libgit2

%description
    This is a Node.js binding to the native libgit2 ("nodegit") and a
    Node.js wrapper for git(1) ("simple-git").

%track
    prog node-git = {
        version   = %{V_nodegit}-%{V_nodegit_snap}
        url       = http://download.openpkg.org/components/versioned/node-git/
        regex     = node-git-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -c
    %patch -p0

%build
    #   build native parts
    (   cd node_modules/nodegit
        HOME=`pwd` npm run prepublish
        HOME=`pwd` npm run rebuild
    ) || exit $?

    #   prune source tree
    rm -rf node_modules/nodegit/vendor
    rm -rf node_modules/nodegit/src
    rm -rf node_modules/nodegit/lifecycleScripts
    rm -rf node_modules/nodegit/include
    rm -f node_modules/nodegit/postinstall.js

    #   prune source tree (standard files)
    find . -name test -type d -print | xargs rm -rf
    find . -name example -type d -print | xargs rm -rf
    find . -name examples -type d -print | xargs rm -rf
    find . -name ChangeLog -type f -print | xargs rm -f
    find . -name CHANGELOG.md -type f -print | xargs rm -f
    find . -name README.md -type f -print | xargs rm -f
    find . -name README.markdown -type f -print | xargs rm -f
    find . -name Readme.md -type f -print | xargs rm -f
    find . -name .npmignore -type f -print | xargs rm -f
    find . -name .travis.yml -type f -print | xargs rm -f
    find . -name LICENSE -type f -print | xargs rm -f
    find . -name LICENSE.txt -type f -print | xargs rm -f
    find . -name LICENCE -type f -print | xargs rm -f
    find . -name License -type f -print | xargs rm -f
    find . -name AUTHORS -type f -print | xargs rm -f
    find . -name CONTRIBUTING.md -type f -print | xargs rm -f
    find . -name HISTORY.md -type f -print | xargs rm -f

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg/simple-git \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg/nodegit

    #   install package
    cp -rp node_modules/simple-git/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg/simple-git/
    cp -rp node_modules/nodegit/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg/nodegit/
    rm -rf node_modules/simple-git
    rm -rf node_modules/nodegit
    cp -rp node_modules/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg/nodegit/node_modules/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

