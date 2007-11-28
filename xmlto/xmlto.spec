##
##  xmlto.spec -- OpenPKG RPM Package Specification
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
Name:         xmlto
Summary:      XML/DocBook and XML/XSL-FO Converter
URL:          http://cyberelk.net/tim/xmlto/
Vendor:       Tim Waugh
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        XML
License:      GPL
Version:      0.0.19
Release:      20071128

#   list of sources
Source0:      http://cyberelk.net/tim/data/xmlto/stable/xmlto-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libxml, libxslt, tetex, docbook, getopt, mktemp
PreReq:       libxml, libxslt, tetex, docbook, getopt, mktemp
AutoReq:      no
AutoReqProv:  no

%description
    xmlto converts an XML input format (DocBook or XSL-FO) into a
    specified output format (PS, PDF, HTML, man, ASCII, XSL-FO, etc.)
    by applying an appropriate XSL-T stylesheet and then performing
    whatever post-processing is necessary.

%track
    prog xmlto = {
        version   = %{version}
        url       = http://cyberelk.net/tim/data/xmlto/stable/
        regex     = xmlto-(\d+\.\d+\.\d+).tar.bz2
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;/bin/bash;@BASH@;g' \
        xmlto.in
    %{l_shtool} subst \
        -e 's;/usr/bin/\([a-z0-9\-\.]*\);`which \1`;g' \
        format/docbook/txt
    %{l_shtool} subst \
        -e 's;sh \("\$(dirname "\$0")\);%{l_bash} \1;g' \
        format/docbook/dvi format/docbook/pdf format/docbook/ps
    %{l_shtool} subst \
        -e 's;bash ;$(BASH) ;g' \
        Makefile.in

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-bash=%{l_bash} \
        --with-getopt=%{l_prefix}/bin/getopt \
        --with-mktemp=%{l_prefix}/bin/mktemp
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

