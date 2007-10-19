##
##  json.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_api_c   0.7
%define       V_api_pl1 1.14
%define       V_api_pl2 0.01
%define       V_api_pl3 0.17
%define       V_api_pl4 1.52
%define       V_api_pl5 1.11
%define       V_api_js  20070927

#   package information
Name:         json
Summary:      JavaScript Object Notation (JSON)
URL:          http://www.json.org/
Vendor:       D. Crockford et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Language
License:      Open Source
Version:      %{V_api_js}
Release:      20071019

#   list of sources
Source0:      http://oss.metaparadigm.com/json-c/json-c-%{V_api_c}.tar.gz
Source1:      http://www.cpan.org/authors/id/M/MA/MAKAMAKA/JSON-%{V_api_pl1}.tar.gz
Source2:      http://www.cpan.org/authors/id/M/MA/MAKAMAKA/JSON-PC-%{V_api_pl2}.tar.gz
Source3:      http://www.cpan.org/authors/id/D/DO/DOWENS/JSON-DWIW-%{V_api_pl3}.tar.gz
Source4:      http://www.cpan.org/authors/id/M/ML/MLEHMANN/JSON-XS-%{V_api_pl4}.tar.gz
Source5:      http://www.cpan.org/authors/id/P/PE/PERIGRIN/JSON-Any-%{V_api_pl5}.tar.gz
Source6:      ftp://ftp.openpkg.org/sources/CPY/VERSIONED/json/json-%{V_api_js}.js
Source7:      http://www.ietf.org/rfc/rfc4627.txt

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl, perl-openpkg, make
PreReq:       OpenPKG, openpkg >= 20040130, perl
AutoReq:      no
AutoReqProv:  no

%description
    JSON (JavaScript Object Notation) is a lightweight data-interchange
    format. It is easy for humans to read and write. It is easy for
    machines to parse and generate. It is based on a subset of the
    JavaScript Programming Language, Standard ECMA-262 3rd Edition.
    JSON is a text format that is completely language independent but
    uses conventions that are familiar to programmers of the C-family
    of languages. These properties make JSON an ideal data-interchange
    language.

%track
    prog json:json-c = {
        version   = %{V_api_c}
        url       = http://oss.metaparadigm.com/json-c/
        regex     = json-c-(__VER__)\.tar\.gz
    }
    prog json:json-pl1 = {
        version   = %{V_api_pl1}
        url       = http://www.cpan.org/authors/id/M/MA/MAKAMAKA/
        regex     = JSON-(__VER__)\.tar\.gz
    }
    prog json:json-pl2 = {
        version   = %{V_api_pl2}
        url       = http://www.cpan.org/authors/id/M/MA/MAKAMAKA/
        regex     = JSON-PC-(__VER__)\.tar\.gz
    }
    prog json:json-pl3 = {
        version   = %{V_api_pl3}
        url       = http://www.cpan.org/authors/id/D/DO/DOWENS/
        regex     = JSON-DWIW-(__VER__)\.tar\.gz
    }
    prog json:json-pl4 = {
        version   = %{V_api_pl4}
        url       = http://www.cpan.org/authors/id/M/ML/MLEHMANN/
        regex     = JSON-XS-(__VER__)\.tar\.gz
        transform = "s/^(\d+\.\d)$/${1}0/; $_"
    }
    prog json:json-pl5 = {
        version   = %{V_api_pl5}
        url       = http://www.cpan.org/authors/id/P/PE/PERIGRIN/
        regex     = JSON-Any-(__VER__)\.tar\.gz
    }
    prog json:json-js = {
        version   = %{V_api_js}
        url       = ftp://ftp.openpkg.org/sources/CPY/VERSIONED/json/
        regex     = json-(__VER__)\.js
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %setup -q -T -D -a 3
    %setup -q -T -D -a 4
    %setup -q -T -D -a 5
    cp %{SOURCE json-%{V_api_js}.js} json.js

%build
    ( cd json-c-%{V_api_c}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ./configure \
          --prefix=%{l_prefix} \
          --disable-shared
      %{l_make} %{l_mflags -O}
    ) || exit $?
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d JSON-%{V_api_pl1} configure build
    %{l_prefix}/bin/perl-openpkg -d JSON-PC-%{V_api_pl2} configure build
    %{l_prefix}/bin/perl-openpkg -d JSON-DWIW-%{V_api_pl3} configure build
    %{l_prefix}/bin/perl-openpkg -d JSON-XS-%{V_api_pl4} configure build
    %{l_prefix}/bin/perl-openpkg -d JSON-Any-%{V_api_pl5} configure build

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd json-c-%{V_api_c}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/json
    %{l_shtool} install -c -m 644 \
        json.js $RPM_BUILD_ROOT%{l_prefix}/share/json/
    %{l_shtool} install -c -m 644 \
        %{SOURCE rfc4627.txt} $RPM_BUILD_ROOT%{l_prefix}/share/json/
    %{l_prefix}/bin/perl-openpkg -d JSON-%{V_api_pl1} install
    %{l_prefix}/bin/perl-openpkg -d JSON-PC-%{V_api_pl2} install
    %{l_prefix}/bin/perl-openpkg -d JSON-DWIW-%{V_api_pl3} install
    %{l_prefix}/bin/perl-openpkg -d JSON-XS-%{V_api_pl4} install
    %{l_prefix}/bin/perl-openpkg -d JSON-Any-%{V_api_pl5} install
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

