##
##  libwmf.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         libwmf
Summary:      Windows Metafile Format (WMF) Conversion Library
URL:          http://wvware.sourceforge.net/libwmf.html
Vendor:       Francis James Franklin
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Graphics
License:      LGPL
Version:      0.2.8.4
Release:      20061104

#   package options
%option       with_x11  no

#   list of sources
Source0:      http://switch.dl.sourceforge.net/sourceforge/wvware/libwmf-%{version}.tar.gz
Patch0:       libwmf.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  X11, libxml, freetype, zlib, png, jpeg, gd, ghostscript >= 8.00
PreReq:       X11, libxml, freetype, zlib, png, jpeg, gd, ghostscript >= 8.00
AutoReq:      no
AutoReqProv:  no

%description
    Libwmf is a library for reading vector images in Microsoft's native
    Windows Metafile Format (WMF) and for either displaying them in,
    e.g., an X window or converting them to more standard/open file
    formats such as, e.g., the W3C's XML-based Scaleable Vector Graphic
    (SVG) format.

%track
    prog libwmf = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/wvware/
        regex     = libwmf-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;-lfreetype;-lfreetype -lz;' \
        -e '/LINENO: error: C[+]* preprocessor/{N;N;N;N;s/.*/:/;}' \
        configure

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-docdir=%{l_prefix}/share/libwmf \
%if "%{with_x11}" == "yes"
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir` \
%else
        --without-x \
%endif
        --with-zlib=%{l_prefix} \
        --with-jpeg=%{l_prefix} \
        --with-png=%{l_prefix} \
        --with-freetype=%{l_prefix} \
        --with-sys-gd=%{l_prefix} \
        --with-gsfontmap=`echo %{l_prefix}/share/ghostscript/[0-9.]*/lib/Fontmap` \
        --with-gsfontdir=%{l_prefix}/share/ghostscript/fonts \
        --with-libxml2=%{l_prefix} \
        --enable-static \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/gtk-2.0
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/libwmf/html
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/libwmf/caolan
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/libwmf/*.html
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/libwmf/*.gif
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/libwmf/*.png
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

