##
##  as-cui.spec -- OpenPKG RPM Package Specification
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
Name:         as-cui
Summary:      Accounting System (AS) Character/Command-Line User Interface (CUI)
URL:          http://www.ossp.org/pkg/tool/as/
Vendor:       Thomas Lotterer
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Finance
License:      GPL
Version:      0.6.5
Release:      20061013

#   list of sources
Source0:      ftp://ftp.ossp.org/pkg/tool/as/as-cui-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl
PreReq:       OpenPKG, openpkg >= 20040130, perl, perl-curses >= 5.8.3, perl-xml, perl-parse >= 5.8.3, perl-crypto >= 5.8.3
AutoReq:      no
AutoReqProv:  no

%description
    Accounting System (AS) is a time tracking and accounting system. AS
    CUI is the character and command-line user interface for Unix.

%track
    prog as-cui = {
        version   = %{version}
        url       = ftp://ftp.ossp.org/pkg/tool/as/
        regex     = as-cui-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    %{l_prefix}/bin/pod2man \
        --section=1 --quotes=none \
        --release="AS CUI %{version}" --center="%{packager}" \
        as-cui.pod >as-cui.1

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/as-cui \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/as-cui \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -m 755 \
        -e 's;^#!perl;#!%{l_prefix}/bin/perl;' \
        -e 's;"as-cui-matrix.pm";"%{l_prefix}/libexec/as-cui/as-cui-matrix.pm";' \
        as-cui $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        as-cui-matrix.pm $RPM_BUILD_ROOT%{l_prefix}/libexec/as-cui/
    %{l_shtool} install -c -m 644 \
        as-cui.bashrc $RPM_BUILD_ROOT%{l_prefix}/etc/as-cui/
    %{l_shtool} install -c -m 644 \
        as-cui.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

