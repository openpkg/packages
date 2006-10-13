##
##  tinyca.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         tinyca
Summary:      Certificate Authority GUI
URL:          http://tinyca.sm-zone.net/
Vendor:       Stephan Martin
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Cryptography
License:      GPL
Version:      0.7.5
Release:      20061013

#   list of sources
Source0:      http://tinyca.sm-zone.net/tinyca2-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
PreReq:       X11, perl, perl-gtk, perl-gtk::with_gtk2 = yes, openssl, infozip
AutoReq:      no
AutoReqProv:  no

%description
    TinyCA is a simple graphical user-interface written in Perl/Tk
    to manage a small Certification Authority (CA).

%track
    prog tinyca = {
        version   = %{version}
        url       = http://tinyca.sm-zone.net/
        regex     = tinyca2-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n tinyca2-%{version}

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/tinyca \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/tinyca/GUI
    %{l_shtool} install -c -m 755 \
        -e 's;#!/usr/bin/perl;#!%{l_prefix}/bin/perl;' \
        -e "s;'\./lib';'%{l_prefix}/libexec/tinyca';g" \
        -e 's;"\./templates";"%{l_prefix}/etc/tinyca";g' \
        -e 's;/usr/bin/openssl;%{l_prefix}/bin/openssl;g' \
        -e 's;/usr/bin/zip;%{l_prefix}/bin/zip;g' \
        tinyca2 $RPM_BUILD_ROOT%{l_prefix}/bin/tinyca
    %{l_shtool} install -c -m 644 \
        templates/[a-z]* $RPM_BUILD_ROOT%{l_prefix}/etc/tinyca/
    %{l_shtool} install -c -m 644 \
        lib/*.pm $RPM_BUILD_ROOT%{l_prefix}/libexec/tinyca/
    %{l_shtool} install -c -m 644 \
        lib/GUI/*.pm $RPM_BUILD_ROOT%{l_prefix}/libexec/tinyca/GUI/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

