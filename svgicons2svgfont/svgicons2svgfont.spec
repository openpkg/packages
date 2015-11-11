##
##  svgicons2svgfont.spec -- OpenPKG RPM Package Specification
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
%define       V_svgicons2svgfont      3.2.0
%define       V_svgicons2svgfont_snap 20151111

#   package information
Name:         svgicons2svgfont
Summary:      Scalable Vector Graphics (SVG) Icons to Font Converter
URL:          https://github.com/nfroidure/svgicons2svgfont
Vendor:       Nicolas Froidure
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Typesetting
License:      MIT
Version:      %{V_svgicons2svgfont}
Release:      20151111

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/svgicons2svgfont/svgicons2svgfont-%{V_svgicons2svgfont}-%{V_svgicons2svgfont_snap}.tar.xz
Source1:      svgicons2svgfont.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101
PreReq:       OpenPKG, openpkg >= 20140101, node

%description
    svgicons2svgfont(1) is a simple tool to merge multiple SVG icons to
    an SVG font.

%track
    prog svgicons2svgfont = {
        version   = %{version}
        url       = https://github.com/nfroidure/svgicons2svgfont/releases
        regex     = v(\d+\.\d+\.d+)
    }

%prep
    %setup -q -c

%build
    find . -name "examples" -type d -print | xargs rm -rf
    find . -name "tests" -type d -print | xargs rm -rf
    find . -name "test" -type d -print | xargs rm -rf
    find . -name ".npmignore" -type f -print | xargs rm -f
    find . -name "README*" -type f -print | xargs rm -f
    find . -name "LICENSE*" -type f -print | xargs rm -f

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/svgicons2svgfont
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE svgicons2svgfont.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/svgicons2svgfont
    cp -rp \
        node_modules/svgicons2svgfont/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/svgicons2svgfont/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

