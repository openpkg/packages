##
##  txt2html.spec -- OpenPKG RPM Specification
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
Name:         txt2html
Summary:      Text to HTML Converter
URL:          http://txt2html.sourceforge.net/
Vendor:       Seth Golub & Kathryn Andersen
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Converter
License:      GPL/Artistic
Version:      2.34
Release:      20050107

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/txt2html/txt2html-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl
PreReq:       OpenPKG, openpkg >= 20040130, perl
AutoReq:      no
AutoReqProv:  no

%description
    txt2html and its underlying HTML::TextToHTML Perl module convert
    plain text files into HTML.

%track
    prog txt2html = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/txt2html/
        regex     = txt2html-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    %{l_shtool} subst \
        -e '/^use MyUpdatePath;/d' \
        -e 's:#!/usr/bin/env perl:#!%{l_prefix}/bin/perl:' \
        -e 's:^\(use strict\):use lib "%{l_prefix}/libexec/txt2html"; \1:' \
        scripts/txt2html.PL
    %{l_shtool} subst \
        -e '/^use MyUpdatePath;/d' \
        -e 's;/usr/local/share/txt2html/txt2html\.dict;%{l_prefix}/share/txt2html/txt2html.dict;' \
        lib/HTML/TextToHTML.PL
    %{l_prefix}/bin/pod2man scripts/txt2html.PL >txt2html.1

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/txt2html/HTML \
        $RPM_BUILD_ROOT%{l_prefix}/share/txt2html
    %{l_shtool} install -c -m 755 \
        scripts/txt2html.PL $RPM_BUILD_ROOT%{l_prefix}/bin/txt2html
    %{l_shtool} install -c -m 644 \
        txt2html.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        lib/HTML/TextToHTML.PL $RPM_BUILD_ROOT%{l_prefix}/libexec/txt2html/HTML/TextToHTML.pm
    %{l_shtool} install -c -m 644 \
        txt2html.dict $RPM_BUILD_ROOT%{l_prefix}/share/txt2html/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

