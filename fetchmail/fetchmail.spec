##
##  fetchmail.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2001 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2001 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2001 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         fetchmail
Summary:      Batch client for POP and IMAP protocols
URL:          http://www.tuxedo.org/~esr/fetchmail/
Vendor:       Eric S. Raymond
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Mail
License:      GPL
Version:      5.9.5
Release:      20011122.0

#   list of sources
Source0:      http://www.tuxedo.org/~esr/fetchmail/fetchmail-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 0.9-20011025.0, openssl, make, flex, bison
PreReq:       OpenPKG, openpkg >= 0.9-20011025.0
AutoReq:      no
AutoReqProv:  no

%description
    Fetchmail is a full-featured, robust, well-documented remote-mail
    retrieval and forwarding utility intended to be used over on-demand
    TCP/IP links (such as SLIP or PPP connections). It supports every
    remote-mail protocol now in use on the Internet: POP2, POP3, RPOP,
    APOP, KPOP, all flavors of IMAP, and ESMTP ETRN. It can even support
    IPv6 and IPSEC.

%prep
    %setup -q 

%build
    PATH="%{l_prefix}/bin:$PATH"; export PATH 
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-ssl=%{l_prefix} \
        --without-kerberos \
        --without-kerberos5 \
        --disable-nls
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

