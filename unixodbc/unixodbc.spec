##
##  unixodbc.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
Distribution: OpenPKG [BASE]
Group:        Database
License:      GPL
Version:      2.2.6
Release:      20030813

#   list of sources
Source0:      http://www.unixodbc.org/unixODBC-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030708, make, gcc, flex, bison
PreReq:       OpenPKG, openpkg >= 20030708
AutoReq:      no
AutoReqProv:  no

%description
    UnixODBC is a full-featured ODBC solution for Unix.

%prep
    %setup -q -n unixODBC-%{version}

%build

%install
    rm -rf $RPM_BUILD_ROOT

    #   shared functions for configuring, building and installing
    configure () {
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        LDFLAGS="%{l_ldflags}" \
        ./configure \
            --prefix=%{l_prefix} \
            --sysconfdir=%{l_prefix}/etc/unixodbc \
            --disable-gui \
            --enable-threads \
            $@
    }
    build () {
        %{l_make} %{l_mflags -O}
    }
    install () {
        %{l_make} %{l_mflags} install \
            prefix=$RPM_BUILD_ROOT%{l_prefix} \
            exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
            sysconfdir=$RPM_BUILD_ROOT%{l_prefix}/etc/unixodbc
    }
    cleanup () {
        %{l_make} %{l_mflags -O} distclean
    }

    #   configure and install package with both static and shared libraries
    configure --enable-static --enable-shared
    build
    install
    cleanup

    #   remember the shared library versions separately
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/unixodbc
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/lib*.so* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/unixodbc/

    #   configure and install package with static libraries only
    configure --enable-static --disable-shared
    build
    install

    #   strip down installation
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

