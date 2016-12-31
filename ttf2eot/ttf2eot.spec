##
##  ttf2eot.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_opkg 0.0.2.2
%define       V_dist 0.0.2-2

#   package information
Name:         ttf2eot
Summary:      TTF to EOT Font Format Conversion Tool
URL:          http://ttf2eot.googlecode.com/
Vendor:       Taviso
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Typesetting
License:      GPL
Version:      %{V_opkg}
Release:      20120102

#   list of sources
Source0:      http://ttf2eot.googlecode.com/files/ttf2eot-%{V_dist}.tar.gz
Patch0:       ttf2eot.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20160101

%description
    ttf2eot is a small utility fort converting TrueType Fonts (TTF)
    to EOT (Embedded OpenType) fonts as used by Internet Explorer
    when using the CSS "@font-face" feature. The code is derived from
    Chromium's WebKit derived code base.

%track
    prog ttf2eot = {
        version   = %{V_dist}
        url       = http://code.google.com/p/ttf2eot/downloads/list
        regex     = ttf2eot-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n ttf2eot-%{V_dist}
    %patch -p0

%build
    %{l_make} %{l_mflags} CXX="%{l_cxx}" CXXFLAGS="%{l_cxxflags} -Wno-multichar"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        ttf2eot $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

