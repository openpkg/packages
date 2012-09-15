##
##  js2coffee.spec -- OpenPKG RPM Package Specification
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
%define       V_zip    20120915
%define       V_subdir 211a219

#   package information
Name:         js2coffee
Summary:      JavaScript to CoffeeScript Translater
URL:          https://github.com/rstacruz/js2coffee
Vendor:       CoffeeScript Community
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Languages
License:      BSD
Version:      %{V_zip}
Release:      20120915

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/js2coffee/js2coffee-%{V_zip}.zip

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101, node, node-underscore, coffeescript

%description
    This is a JavaScript to CoffeeScript translater, written in
    CoffeeScript.

%track
    prog js2coffee = {
        version   = %{version}
        url       = http://download.openpkg.org/components/versioned/js2coffee/
        regex     = js2coffee-(__VER__)\.zip
    }

%prep
    %setup -q -n rstacruz-js2coffee-%{V_subdir}

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/js2coffee
    %{l_shtool} install -c -m 755 \
        -e 's;/lib;/lib/js2coffee;g' \
        -e 's;/usr/bin/env coffee;%{l_prefix}/bin/coffee;' \
        bin/js2coffee $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        lib/*.js lib/*.coffee \
        $RPM_BUILD_ROOT%{l_prefix}/lib/js2coffee/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

