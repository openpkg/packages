##
##  pegjs.spec -- OpenPKG RPM Package Specification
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
%define       V_version  0.7.x
%define       V_date     20130728

#   package information
Name:         pegjs
Summary:      PEG-based Parser Generator for JavaScript
URL:          http://pegjs.majda.cz/
Vendor:       David Majda
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CompilerCompiler
License:      MIT
Version:      %{V_version}
Release:      20130728

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/pegjs/pegjs-%{V_date}.zip
Source1:      pegjs.sh
Patch0:       pegjs.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20120101
PreReq:       OpenPKG, openpkg >= 20120101, node

%description
    PEG.js is a parser generator for JavaScript based on the parsing
    expression grammar formalism. It enables you to easily bulid fast
    parsers which process complex data or computer languages. You can
    use it as an underlying tool when writing various data processors,
    transformers, interpreters, or compilers.

%track
    prog pegjs = {
        version   = %{V_date}
        url       = http://download.openpkg.org/components/versioned/pegjs/
        regex     = pegjs-(__VER__)\.zip
    }

%prep
    %setup -q -n pegjs-master
    %patch -p0

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pegjs
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE pegjs.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/pegjs
    %{l_shtool} install -c -m 644 \
        -e 's;\.\./lib/peg;%{l_prefix}/lib/pegjs/peg.js;' \
        bin/pegjs \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pegjs/cli.js
    cp -rp lib/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pegjs/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

