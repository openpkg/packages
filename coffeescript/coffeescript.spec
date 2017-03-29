##
##  coffeescript.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         coffeescript
Summary:      CoffeeScript Language Compiler
URL:          http://coffeescript.org/
Vendor:       Jeremy Ashkenas
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      1.12.4
Release:      20170329

#   list of sources
Source0:      http://registry.npmjs.org/coffee-script/-/coffee-script-%{version}.tgz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    CoffeeScript is a concise functional programming style language that
    compiles into JavaScript.

%track
    prog coffeescript = {
        version   = %{version}
        url       = https://github.com/jashkenas/coffeescript/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -c

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node_modules/coffee-script
    %{l_shtool} install -c -m 755 \
        -e 's;/lib;/lib/node_modules;g' \
        -e 's;/usr/bin/env node;%{l_prefix}/bin/node;' \
        package/bin/coffee $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 755 \
        -e 's;/lib;/lib/node_modules;g' \
        -e 's;/usr/bin/env node;%{l_prefix}/bin/node;' \
        package/bin/cake $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        -e 's;\.\./\.\./package\.json;./package.json;' \
        -e 's;\.\./\.\./bin/coffee;../../../bin/coffee;' \
        package/package.json \
        package/lib/coffee-script/*.js \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node_modules/coffee-script/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

