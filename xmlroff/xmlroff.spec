##
##  xmlroff.spec -- OpenPKG RPM Package Specification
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
Name:         xmlroff
Summary:      XSL-FO Formatting Toolkit
URL:          http://xmlroff.org/
Vendor:       Tony Graham
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Typesetting
License:      GPL
Version:      0.4.0
Release:      20070315

#   list of sources
Source0:      http://switch.dl.sourceforge.net/xmlroff/xmlroff-%{version}.tar.gz
Patch0:       xmlroff.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, pkgconfig, perl
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  popt, glib, libxml, libxslt, freetype, fontconfig, libgnomeprint, pango, pangoxsl, cairo
PreReq:       popt, glib, libxml, libxslt, freetype, fontconfig, libgnomeprint, pango, pangoxsl, cairo
AutoReq:      no
AutoReqProv:  no

%description
    Xmlroff is an XSL formatter written in C that produces PDF and
    PostScript. That is, it creates formatted output -- pages containing
    text in a variety of type styles and sizes -- from an input XML
    document and an XSL stylesheet (which is also XML). This processing
    model is defined in the XSL Recommendation that was developed by
    the W3C. Xmlroff is a command line program, but the bulk of the XSL
    formatting is implemented as a C library (libfo) that can be linked
    with any program that requires XSL formatting capability.

%track
    prog xmlroff = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/xmlroff/
        regex     = xmlroff-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lfontconfig" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-gp \
        --with-popt=%{l_prefix} \
        --with-html-dir=%{l_prefix}/share \
        --with-libxslt-prefix=%{l_prefix} \
        --enable-cairo \
        --disable-pangoxsl \
        --disable-libfo-debug \
        --disable-rebuilds \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libpangoxsl*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig/pangoxsl.pc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/pangoxsl
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/pangoxsl
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

