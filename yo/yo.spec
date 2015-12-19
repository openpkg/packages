##
##  yo.spec -- OpenPKG RPM Package Specification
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
%define       V_yo      1.5.0
%define       V_yo_snap 20151219

#   package information
Name:         yo
Summary:      JavaScript Scaffolding Tool
URL:          http://yeoman.io/
Vendor:       Addy Osmani, Sindre Sorhus, et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_yo}
Release:      20151219

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/yeoman/yo-%{V_yo}-%{V_yo_snap}.tar.gz
Source1:      yo.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101, node

%description
    Yo is the JavaScript scaffolding tool of the Yeoman project.

%track
    prog yo = {
        version   = %{version}
        url       = http://download.openpkg.org/components/versioned/yeoman/
        regex     = yo-(\d+\.\d+\.d+)-(\d+)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    mv  "node_modules/yo/node_modules/yeoman-doctor/node_modules/twig/docs/release checklist.md" \
        "node_modules/yo/node_modules/yeoman-doctor/node_modules/twig/docs/release-checklist.md"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/yo
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE yo.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/yo
    find . -name "attributes_test" -type d -print | xargs rm -rf
    find . -name "tests" -type d -print | xargs rm -rf
    find . -name "examples" -type d -print | xargs rm -rf
    find . -name "readme.md" -type f -print | xargs rm -f
    find . -name "README.md" -type f -print | xargs rm -f
    cp -rp \
        node_modules/yo/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/yo/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

