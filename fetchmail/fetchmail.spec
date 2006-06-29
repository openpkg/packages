##
##  fetchmail.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_dist 6.3.4
%define       V_opkg 6.3.4

#   package information
Name:         fetchmail
Summary:      Batch client for POP and IMAP protocols
URL:          http://www.fetchmail.info/
Vendor:       Eric S. Raymond
Packager:     OpenPKG
Distribution: OpenPKG
Class:        BASE
Group:        Mail
License:      GPL
Version:      %{V_opkg}
Release:      20060629

#   package options
%option       with_conf  no

#   list of sources
Source0:      http://download.berlios.de/fetchmail/fetchmail-%{V_dist}.tar.bz2
Source1:      rc.fetchmail
Source2:      fetchmail.master
Source3:      fetchmail.users
Patch0:       fetchmail.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, flex, bison, config
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  openssl
PreReq:       openssl
%if "%{with_conf}" == "yes"
PreReq:       python
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Fetchmail is a full-featured, robust, well-documented remote-mail
    retrieval and forwarding utility intended to be used over on-demand
    TCP/IP links (such as SLIP or PPP connections). It supports every
    remote-mail protocol now in use on the Internet: POP2, POP3, RPOP,
    APOP, KPOP, all flavors of IMAP, and ESMTP ETRN. It can even support
    IPv6 and IPSEC.

%track
    prog fetchmail = {
        version   = %{V_dist}
        url       = http://developer.berlios.de/project/showfiles.php?group_id=1824
        regex     = fetchmail-(__VER__(-rc\d+)?)\.tar\.(gz|bz2)
    }

%prep
    %setup -q -n fetchmail-%{V_dist}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-ssl=%{l_prefix} \
        --without-kerberos \
        --without-kerberos5 \
        --without-hesiod \
        --disable-nls
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/fetchmail \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fetchmail \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fetchmail.master} \
        %{SOURCE fetchmail.users} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fetchmail/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE rc.fetchmail} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

%if "%{with_conf}" != "yes"
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/bin/fetchmailconf
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/man/man1/fetchmailconf.1
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/python
%endif

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/fetchmail/fetchmail.master' \
        '%config %{l_prefix}/etc/fetchmail/fetchmail.users'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} fetchmail status 2>/dev/null`
    [ ".$fetchmail_active" = .yes ] && %{l_rc} fetchmail restart
    exit 0

%preun
    #   before erase, stop service
    [ $1 -eq 0 ] || exit 0
    %{l_rc} fetchmail stop 2>/dev/null
    exit 0

