##
##  pgpdump.spec -- OpenPKG RPM Specification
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
Name:         pgpdump
Summary:      OpenPGP Packet Dumper
URL:          http://pgp.iijlab.net/pgpdump.html
Vendor:       Kazu Yamamoto
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Cryptography
License:      GPL
Version:      0.24
Release:      20050115

#   list of sources
Source0:      ftp://pgp.iijlab.net/pub/pgp/tools/pgpdump-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, zlib, bzip2
PreReq:       OpenPKG, openpkg >= 20040130, zlib, bzip2
AutoReq:      no
AutoReqProv:  no

%description
    pgpdump is a PGP packet visualizer which displays the packet format of
    OpenPGP (RFC 2440 + bis) and PGP version 2 (RFC 1991). Its goal is to
    ease understanding of an otherwise very difficult to read data structure
    (ASCII armored PGP encoded text). A good example of how pgpdump can be
    used is found at http://www.pgpdump.net/

%track
    prog pgpdump = {
        version   = %{version}
        url       = http://www.pgpdump.net/version.html
        regex     = pgpdump-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags}" \
    LDFLAGS="%{l_ldflags}"
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O} \
       CC="%{l_cc}" \
       CFLAGS="%{l_cflags -O} %{l_cppflags}" \
       LIBS="%{l_ldflags} -lbz2 -lz"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        pgpdump $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        pgpdump.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

