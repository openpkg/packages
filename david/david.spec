##
##  david.spec -- OpenPKG RPM Package Specification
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
%define       V_david      5.0.0
%define       V_david_snap 20141214

#   package information
Name:         david
Summary:      Node Module Dependency Watcher
URL:          http://david-dm.org/
Vendor:       Alan Shaw
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Archiver
License:      MIT
Version:      %{V_david}
Release:      20141214

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/david/david-%{V_david}-%{V_david_snap}.tar.gz
Source1:      david.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101, node

%description
   David gets you an overview of your Node/NPM project dependencies,
   the version you use and the latest available, so you can quickly see
   what's drifting.

%track
    prog david = {
        version   = %{version}
        url       = https://github.com/alanshaw/david/releases
        regex     = v(\d+\.\d+\.\d+)
    }

%prep
    %setup -q -c

%build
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
    find . -name "test*" -type d -print | xargs rm -rf
    find . -name "example*" -type d -print | xargs rm -rf
    find . -name "script*" -type d -print | xargs rm -rf
    rm -rf node_modules/david/node_modules/npm/doc
    rm -rf node_modules/david/node_modules/npm/html
    rm -rf node_modules/david/node_modules/npm/man

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/david
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE david.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/david
    cp -rp \
        node_modules/david/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/david/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

