##
##  dsniff.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         dsniff
Summary:      Tools for network auditing and penetration testing
URL:          http://www.monkey.org/~dugsong/dsniff/
Vendor:       Dug Song
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Network
License:      BSD-style
Version:      2.3
Release:      20030323

#   list of sources
Source0:      http://www.monkey.org/~dugsong/dsniff/dsniff-%{version}.tar.gz
Patch0:       dsniff.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, db, db::with_compat = yes, openssl, libpcap, libnet, libnids
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no

%description
    Dsniff is a collection of tools for network auditing and penetration
    testing. dsniff, filesnarf, mailsnarf, msgsnarf, urlsnarf, and
    webspy passively monitor a network for interesting data (passwords,
    e-mail, files, etc.). arpspoof, dnsspoof, and macof facilitate the
    interception of network traffic normally unavailable to an attacker
    (e.g, due to layer-2 switching). sshmitm and webmitm implement
    active monkey-in-the-middle attacks against redirected SSH and HTTPS
    sessions by exploiting weak bindings in ad-hoc PKI.

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --libdir=%{l_prefix}/share/dsniff \
        --without-x \
        --with-db=%{l_prefix} \
        --with-libpcap=%{l_prefix} \
        --with-libnet=%{l_prefix} \
        --with-libnids=%{l_prefix} \
        --with-openssl=%{l_prefix}
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        install_prefix=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

