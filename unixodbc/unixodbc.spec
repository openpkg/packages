##
##  unixodbc.spec -- OpenPKG RPM Specification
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
Name:         unixodbc
Summary:      Unix ODBC Toolkit
URL:          http://www.unixodbc.org/
Vendor:       Peter Harvey, Nick Gorham
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Database
License:      GPL
Version:      2.2.10
Release:      20041104

#   list of sources
Source0:      http://www.unixodbc.org/unixODBC-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc, flex, bison
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    UnixODBC is a full-featured ODBC solution for Unix.

%track
    prog unixodbc = {
        version   = %{version}
        url       = http://www.unixodbc.org/download.html
        regex     = unixODBC-(__VER__)\.tar\.gz
      dlexplicit = http://www.unixodbc.org/unixODBC-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n unixODBC-%{version}

%build
    %{l_shtool} subst \
        -e 's;\(--mode=link $(CCLD)\);\1 -static;' \
        exe/Makefile.in
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/unixodbc \
        --disable-gui \
        --disable-drivers \
        --enable-threads \
        --enable-static \
        --with-pic \
        --enable-shared \
        --without-pth
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT

    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        sysconfdir=$RPM_BUILD_ROOT%{l_prefix}/etc/unixodbc

    #   strip down installation
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%config %{l_prefix}/etc/unixodbc/*.ini'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

