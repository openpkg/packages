##
##  sweetjs.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         sweetjs
Summary:      JavaScript Macro Language
URL:          http://sweetjs.org/
Vendor:       ?
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      ?
Version:      0.1.1
Release:      20121117

#   list of sources
Source0:      https://github.com/mozilla/sweet.js/archive/v%{version}.tar.gz
Source1:      sjs.sh
Source2:      escodegen.js
Source3:      optimist.js
Source4:      wordwrap.js
Patch0:       sweetjs.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101, node

%description
    ?

%track
    prog sweetjs = {
        version   = %{version}
        url       = https://github.com/mozilla/sweet.js/archive/v0.1.1.tar.gz
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n sweet.js-%{version}
    %patch -p0

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/sweetjs
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE sjs.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/sjs
    %{l_shtool} install -c -m 644 \
        %{SOURCE escodegen.js} \
        %{SOURCE optimist.js} \
        %{SOURCE wordwrap.js} \
        lib/*.js \
        $RPM_BUILD_ROOT%{l_prefix}/lib/sweetjs/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

