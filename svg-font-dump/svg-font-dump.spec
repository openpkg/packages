##
##  svg-font-dump.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_svg_font_dump      0.1.0
%define       V_svg_font_dump_snap 20161003

#   package information
Name:         svg-font-dump
Summary:      Dump Scalable Vector Graphics (SVG) Font into Individual SVG Files
URL:          https://github.com/fontello/svg-font-dump
Vendor:       Kir Belevich, Vitaly Puzrin
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Typesetting
License:      MIT
Version:      %{V_svg_font_dump}
Release:      20161003

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/svg-font-dump/svg-font-dump-%{V_svg_font_dump}-%{V_svg_font_dump_snap}.tar.xz
Source1:      svg-font-dump.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    This is a small utility which dump an SVG font into indivual SVG
    files, one for each glyph of the font.

%track
    prog svg-font-dump = {
        version   = %{version}
        url       = https://github.com/fontello/svg-font-dump/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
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
        $RPM_BUILD_ROOT%{l_prefix}/lib/svg-font-dump
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE svg-font-dump.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/svg-font-dump
    cp -rp \
        node_modules/svg-font-dump/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/svg-font-dump/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

