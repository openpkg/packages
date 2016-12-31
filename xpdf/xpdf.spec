##
##  xpdf.spec -- OpenPKG RPM Package Specification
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
%define       V_base       3.04
%define       V_patchlevel 0

#   package information
Name:         xpdf
Summary:      Portable Document Format (PDF) Viewer
URL:          http://foolabs.com/xpdf/
Vendor:       FooLabs
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Postscript
License:      GPL
Version:      %{V_base}pl%{V_patchlevel}
Release:      20140719

#   list of sources
Source0:      ftp://ftp.foolabs.com/pub/xpdf/xpdf-%{V_base}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  freetype >= 2.2, png
PreReq:       freetype >= 2.2, png

%description
    Xpdf is an open source viewer for Portable Document Format (PDF)
    files, sometimes also called 'Acrobat' files, from the name of
    Adobe's PDF software. The Xpdf project also includes a PDF text
    extractor, PDF-to-PostScript converter, and various other utilities.

%track
    prog xpdf = {
        version   = %{V_base}
        url       = http://foolabs.com/xpdf/download.html
        regex     = xpdf-(__VER__)\.tar\.gz
    }
    prog xpdf:patchlevel = {
        version   = %{V_patchlevel}
        url       = http://foolabs.com/xpdf/download.html
        regex     = xpdf-%{V_base}pl(__VER__)\.patch
    }

%prep
    %setup -q -n xpdf-%{V_base}

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags} `%{l_prefix}/bin/freetype-config --cflags`" \
    CXXFLAGS="%{l_cxxflags -O} %{l_cppflags} `%{l_prefix}/bin/freetype-config --cflags`" \
    CPPFLAGS="%{l_cppflags} `%{l_prefix}/bin/freetype-config --cflags`" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="`%{l_prefix}/bin/freetype-config --libs` -lpng -lz -lm" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --sysconfdir=%{l_prefix}/etc/xpdf \
        --without-x \
        --with-freetype2-includes=%{l_prefix}/include \
        --with-freetype2-library=%{l_prefix}/lib \
        --enable-a4-paper
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_shtool} subst \
        -e 's;/usr/local/share/ghostscript/fonts;%{l_prefix}/share/ghostscript/fonts;' \
        $RPM_BUILD_ROOT%{l_prefix}/etc/xpdf/xpdfrc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/xpdf/*'

%files -f files

%clean

