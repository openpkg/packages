##
##  pdf2svg.spec -- OpenPKG RPM Specification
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

#   FIXME MSvB: Still requires missing Math::Matrix;
#   FIXME MSvB: Still requires missing PDF::API2;
#   FIXME MSvB: Still requires missing Text::Iconv;
#   FIXME MSvB: Still requires missing Text::PDF::File;
#   FIXME MSvB: Still requires missing Text::PDF::Utils;

#   package information
Name:         pdf2svg
Summary:      PDF to SVG Converter
URL:          http://www.solidcode.net/pdf2svg/
Vendor:       Erik Terpstra
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        JUNK
Group:        Converter
License:      GPL
Version:      0.1.1
Release:      20050121

#   list of sources
Source0:      http://www.solidcode.net/pdf2svg/releases/pdf2svg.%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl
PreReq:       OpenPKG, openpkg >= 20040130, perl
AutoReq:      no
AutoReqProv:  no

%description
    A tool to convert PDF documents to SVG, PDF2SVG generates an SVG file or
    a directory with multiple SVG files (1 per page) from a source PDF file.

%track
    prog pdf2svg = {
        version   = %{version}
        url       = http://www.solidcode.net/pdf2svg/releases/
        regex     = pdf2svg.(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n pdf2svg

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/pdf2svg
    %{l_shtool} install -c -m 755 \
        -e 's;#!/usr/bin/perl;#!%{l_prefix}/bin/perl;g' \
        -e 's:use strict;:use strict; use lib "%{l_prefix}/libexec/pdf2svg";:' \
        pdf2svg $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        *.pm $RPM_BUILD_ROOT%{l_prefix}/libexec/pdf2svg/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

