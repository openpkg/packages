##
##  svg2ttf.spec -- OpenPKG RPM Package Specification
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
%define       V_svg2ttf      4.0.2
%define       V_svg2ttf_snap 20161003

#   package information
Name:         svg2ttf
Summary:      Scalable Vector Graphics (SVG) to TrueType Converter
URL:          https://github.com/fontello/svg2ttf
Vendor:       Kir Belevich
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Typesetting
License:      MIT
Version:      %{V_svg2ttf}
Release:      20161003

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/svg2ttf/svg2ttf-%{V_svg2ttf}-%{V_svg2ttf_snap}.tar.xz
Source1:      svg2ttf.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    This is a small utility which converts SVG fonts to TTF format. It
    was initially written for the Fontello icon font generation service.

%track
    prog svg2ttf = {
        version   = %{version}
        url       = https://github.com/fontello/svg2ttf/releases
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
        $RPM_BUILD_ROOT%{l_prefix}/lib/svg2ttf
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE svg2ttf.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/svg2ttf
    cp -rp \
        node_modules/svg2ttf/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/svg2ttf/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

