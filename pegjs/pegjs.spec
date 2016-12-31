##
##  pegjs.spec -- OpenPKG RPM Package Specification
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
Name:         pegjs
Summary:      PEG-based Parser Generator for JavaScript
URL:          http://pegjs.org/
Vendor:       David Majda
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CompilerCompiler
License:      MIT
Version:      0.10.0
Release:      20160819

#   list of sources
Source0:      https://github.com/pegjs/pegjs/archive/v%{version}.tar.gz
Source1:      pegjs.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    PEG.js is a parser generator for JavaScript based on the parsing
    expression grammar formalism. It enables you to easily bulid fast
    parsers which process complex data or computer languages. You can
    use it as an underlying tool when writing various data processors,
    transformers, interpreters, or compilers.

%track
    prog pegjs = {
        version   = %{version}
        url       = https://github.com/pegjs/pegjs/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q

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

