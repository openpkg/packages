##
##  htmlmin.spec -- OpenPKG RPM Package Specification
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
%define       V_htmlmin      0.7.2
%define       V_htmlmin_snap 20150711

#   package information
Name:         htmlmin
Summary:      HTML Minifier
URL:          https://github.com/kangax/html-minifier
Vendor:       Juriy Zaytsev
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_htmlmin}
Release:      20150711

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/htmlmin/htmlmin-%{V_htmlmin}-%{V_htmlmin_snap}.tar.gz
Source1:      htmlmin.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101
PreReq:       OpenPKG, openpkg >= 20140101, node

%description
    HTML Minifier is a highly configurable, well-tested,
    Javascript-based HTML minifier, with lint-like capabilities.

%track
    prog htmlmin = {
        version   = %{version}
        url       = https://github.com/kangax/html-minifier/releases
        regex     = v(\d+\.\d+\.d+)
    }

%prep
    %setup -q -c

%build
    find . -name "README.md" -print | xargs rm -f
    find . -name ".npmignore" -print | xargs rm -f

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/htmlmin
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE htmlmin.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/htmlmin
    cp -rp \
        node_modules/html-minifier/package.json \
        node_modules/html-minifier/cli.js \
        node_modules/html-minifier/dist \
        node_modules/html-minifier/node_modules \
        $RPM_BUILD_ROOT%{l_prefix}/lib/htmlmin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

