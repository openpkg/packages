##
##  xpdf.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2011 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_base       3.02
%define       V_patchlevel 5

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
Release:      20101022

#   package options
%option       with_x11  yes

#   list of sources
Source0:      ftp://ftp.foolabs.com/pub/xpdf/xpdf-%{V_base}.tar.gz
Patch0:       ftp://ftp.foolabs.com/pub/xpdf/xpdf-%{V_base}pl1.patch
Patch1:       ftp://ftp.foolabs.com/pub/xpdf/xpdf-%{V_base}pl2.patch
Patch2:       ftp://ftp.foolabs.com/pub/xpdf/xpdf-%{V_base}pl3.patch
Patch3:       ftp://ftp.foolabs.com/pub/xpdf/xpdf-%{V_base}pl4.patch
Patch4:       ftp://ftp.foolabs.com/pub/xpdf/xpdf-%{V_base}pl5.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  freetype >= 2.2, t1lib
PreReq:       freetype >= 2.2, t1lib
%if "%{with_x11}" == "yes"
BuildPreReq:  X11, xpm, openmotif
PreReq:       X11, xpm, openmotif
%endif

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
    %patch -p1 -P 0
    %patch -p1 -P 1
    %patch -p1 -P 2
    %patch -p1 -P 3
    %patch -p1 -P 4

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags} `%{l_prefix}/bin/freetype-config --cflags`" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="`%{l_prefix}/bin/freetype-config --libs`" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/xpdf \
%if "%{with_x11}" == "yes"
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir` \
        --with-appdef-dir=%{l_prefix}/share/xpdf \
        --with-Xpm-includes=%{l_prefix}/include \
        --with-Xpm-library=%{l_prefix}/lib \
%else
        --without-x \
%endif
        --with-t1-includes=%{l_prefix}/include \
        --with-t1-library=%{l_prefix}/lib \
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

