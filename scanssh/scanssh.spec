##
##  scanssh.spec -- OpenPKG RPM Specification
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
Name:         scanssh
Summary:      Secure Shell (SSH)
URL:          http://www.monkey.org/~provos/scanssh/
Vendor:       Niels Provos
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Security
License:      BSD
Version:      2.0
Release:      20041007

#   list of sources
Source0:      http://www.monkey.org/~provos/scanssh-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, libdnet, libevent, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130, libdnet, libevent
BuildPreReq:  openssl, libpcap
PreReq:       openssl, libpcap
AutoReq:      no
AutoReqProv:  no

%description
    ScanSSH is a protocol scanner which scans a list of addresses and
    networks for running SSH protocol servers and their version numbers.
    scanssh protocol scanner supports random selection of IP addresses
    from large network ranges and is useful for gathering statistics on
    the deployment of SSH protocol servers in a company or the Internet
    as whole.

%track
    prog scanssh = {
        version   = %{version}
        url       = http://www.monkey.org/~provos/scanssh/
        regex     = scanssh-(__VER__)\.tar\.gz
        transform = "s/^(\\d+\\.\\d)([^\\d]+)$/${1}0${2}/; $_"
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;LIBS=$EVENTLIB;LIBS="$LIBS $EVENTLIB";' \
        configure

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags openssl .}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lcrypto" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* 2>/dev/null || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

