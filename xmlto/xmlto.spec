##
##  xmlto.spec -- OpenPKG RPM Specification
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
Name:         xmlto
Summary:      XML/DocBook and XML/XSL-FO Converter
URL:          http://cyberelk.net/tim/xmlto/
Vendor:       Tim Waugh
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        SGML
License:      GPL
Version:      0.0.18
Release:      20040207

#   list of sources
Source0:      http://cyberelk.net/tim/data/xmlto/stable/xmlto-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, libxml, libxslt, docbook, getopt, mktemp
PreReq:       OpenPKG, openpkg >= 20040130, libxml, libxslt, docbook, getopt, mktemp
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
        -e 's;/usr/bin/\([a-z]*\);`which \1`;g' \
        format/docbook/txt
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

