##
##  jshint.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2013 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_jshint      1.1.0
%define       V_jshint_deps 20130306

#   package information
Name:         jshint
Summary:      JavaScript Linting Tool
URL:          http://www.jshint.com/
Vendor:       JSHint Community
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_jshint}
Release:      20130306

#   list of sources
Source0:      https://github.com/jshint/jshint/archive/%{V_jshint}.tar.gz
Source1:      http://download.openpkg.org/components/versioned/jshint/jshint-deps-%{V_jshint_deps}.tar.gz
Source2:      jshint.sh
Source3:      jshint.txt

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101, node

%description
    JSHint is a JavaScript program that looks for problems in JavaScript
    programs. It is a code quality tool.

%track
    prog jshint = {
        version   = %{version}
        url       = https://github.com/jshint/jshint/tags
        regex     = (\d+\.\d+\.d+)
    }

%prep
    %setup -q -n jshint-%{version}
    %setup -q -D -T -a 1

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/cat1 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/jshint
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE jshint.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/jshint
    %{l_shtool} install -c -m 644 \
        %{SOURCE jshint.txt} \
        $RPM_BUILD_ROOT%{l_prefix}/man/cat1/jshint.1
    cp -rp \
        package.json bin src node_modules \
        $RPM_BUILD_ROOT%{l_prefix}/lib/jshint/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

