##
##  libxml.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         libxml
Summary:      Extensible Markup Language (XML) Parsing Library
URL:          http://xmlsoft.org/
Vendor:       Daniel Veillard
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        SGML
License:      LGPL
Version:      2.6.17
Release:      20050117

#   list of sources
Source0:      ftp://xmlsoft.org/libxml2-%{version}.tar.gz
Patch0:       libxml.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, zlib, libiconv, make
PreReq:       OpenPKG, openpkg >= 20040130, zlib, libiconv
AutoReq:      no
AutoReqProv:  no

%description
    LibXML is a Extensible Markup Language (XML) C library developped
    for the Gnome project. It provides an (optionally validating) XML
    parser, XPath and XPointer implementations, DOM and SAX interfaces
    and support fetching remote resources via HTTP and FTP.

%track
    prog libxml = {
        version   = %{version}
        url       = ftp://xmlsoft.org/
        regex     = libxml2-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n libxml2-%{version}
    %patch -p0
    %{l_shtool} subst \
        -e '/LINENO: error: C[+]* preprocessor/{N;N;N;N;s/.*/:/;}' \
        configure

%build
    %{l_shtool} subst \
        -e 's;/etc/sgml/catalog;%{l_prefix}/share/sgml/catalog;g' \
        -e 's;/etc/xml/catalog;%{l_prefix}/share/sgml/catalog.xml;g' \
        catalog.c xmlcatalog.c
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lz -liconv" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-iconv=%{l_prefix} \
        --disable-shared \
        --disable-corba \
        --without-threads \
        --without-python
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/aclocal' \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

