##
##  tcpdump.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         tcpdump
Summary:      Network Packet Dumping Tool
URL:          http://www.tcpdump.org/
Vendor:       The Tcpdump Group
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Capturing
License:      GPL
Version:      3.9.8
Release:      20070926

#   list of sources
Source0:      http://www.tcpdump.org/release/tcpdump-%{version}.tar.gz
Patch0:       tcpdump.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, autoconf
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libpcap, openssl
PreReq:       libpcap, openssl
AutoReq:      no
AutoReqProv:  no

%description
    Tcpdump is a real-time network packet capturing and dumping tool.
    Despite its historical name, it is a general purpose network tool,
    not just usable for TCP packets.

%track
    prog tcpdump = {
        version   = %{version}
        url       = http://www.tcpdump.org/release/
        regex     = tcpdump-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    %{l_prefix}/bin/autoconf
    options=""
    case "%{l_platform -t}" in
        *-freebsd[567].* | *-sunos5.1[01] | *-sunos5.9 | *-linux2.[46]* ) options="--enable-ipv6" ;;
    esac
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags openssl} -DOPENSSL_DES_LIBDES_COMPATIBILITY" \
    CPPFLAGS="%{l_cppflags openssl}" \
    LDFLAGS="%{l_ldflags}" \
    GREP="grep" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-crypto \
        $options
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

