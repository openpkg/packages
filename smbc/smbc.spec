##
##  smbc.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         smbc
Summary:      SMB Text-Mode Client
URL:          http://www.air.rzeszow.pl/smbc/smbc/
Vendor:       Rafal Michniewicz
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Filesystem
License:      GPL
Version:      0.7.3
Release:      20040517

#   list of sources
Source0:      http://www.air.rzeszow.pl/smbc/smbc/%{version}/smbc-%{version}.tgz
Patch0:       smbc.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libsmbclient, libiconv, gettext, popt, ncurses
PreReq:       libsmbclient, libiconv, gettext, popt, ncurses
AutoReq:      no
AutoReqProv:  no

%description
    Simple Samba Commander (SMBC) is a text mode SMB network commander.
    In SMBC, you can browse the local network or you can use the search
    function to find the files. You can also download/upload files and
    directories or create them both locally and remotely. SMBC has a
    resume function, supports UTF-8 characters, and is multilingual.

%track
    prog smbc = {
        version   = %{version}
        url       = http://www.air.rzeszow.pl/smbc/smbc/en/download.php
        regex     = smbc/(__VER__)/
    }

%prep
    %setup -q -n smbc
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/smbc \
        --with-libiconv-prefix=%{l_prefix} \
        --with-libintl-prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    mv  $RPM_BUILD_ROOT%{l_prefix}/share/smbc/doc/sample.smbcrc \
        $RPM_BUILD_ROOT%{l_prefix}/share/smbc/sample.smbcrc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/smbc/doc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/smbc/locale
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

