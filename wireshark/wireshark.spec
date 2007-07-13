##
##  wireshark.spec -- OpenPKG RPM Package Specification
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
Name:         wireshark
Summary:      Graphical Realtime Network Protocol Analyzer
URL:          http://www.wireshark.org/
Vendor:       Gerald Combs
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Capturing
License:      GPL
Version:      0.99.6
Release:      20070713

#   package options
%option       with_gui     yes
%option       with_zlib    yes
%option       with_adns    yes
%option       with_pcre    yes
%option       with_snmp    yes
%option       with_ssl     yes

#   list of sources
Source0:      http://www.wireshark.org/download/src/wireshark-%{version}.tar.gz
Patch0:       wireshark.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make, perl, sed, pkgconfig
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libpcap, gcrypt, glib2
PreReq:       libpcap, gcrypt, glib2
%if "%{with_gui}" == "yes"
BuildPreReq:  gtk2
PreReq:       gtk2
%endif
%if "%{with_zlib}" == "yes"
BuildPreReq:  zlib
PreReq:       zlib
%endif
%if "%{with_ssl}" == "yes"
BuildPreReq:  openssl
PreReq:       openssl
%endif
%if "%{with_snmp}" == "yes"
BuildPreReq:  snmp
PreReq:       snmp
%endif
%if "%{with_adns}" == "yes"
BuildPreReq:  adns
PreReq:       adns
%endif
%if "%{with_pcre}" == "yes"
BuildPreReq:  pcre
PreReq:       pcre
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Wireshark is a free network protocol analyzer for Unix and Windows.
    It allows you to examine data from a live network or from a capture
    file on disk. You can interactively browse the capture data, viewing
    summary and detail information for each packet. Wireshark has several
    powerful features, including a rich display filter language and the
    ability to view the reconstructed stream of a TCP session.

%track
    prog wireshark = {
        version   = %{version}
        url       = http://www.wireshark.org/download/src/
        regex     = wireshark-(__VER__)\.tar\.(bz2|gz)
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;-Werror;;g' \
        configure Makefile.in */Makefile.in
    %{l_shtool} subst \
        -e 's;-Wl,-static *;;g' \
        -e 's;-all-static *;;g' \
        -e 's;-static *;;g' \
        Makefile.in
    %{l_shtool} subst \
        -e 's;\([, ]\)encrypt;\1myencrypt;g' \
        epan/radius_dict.c

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --sysconfdir=%{l_prefix}/etc/wireshark \
        --with-plugins=%{l_prefix}/libexec/wireshark \
        --enable-tshark \
%if "%{with_gui}" == "yes"
        --enable-wireshark \
        --enable-gtk2 \
        --with-glib-prefix=%{l_prefix} \
        --with-gtk-prefix=%{l_prefix} \
%else
        --disable-wireshark \
%endif
        --with-pcap=%{l_prefix} \
        --with-libgcrypt-prefix=%{l_prefix} \
%if "%{with_zlib}" == "yes"
        --with-zlib=%{l_prefix} \
%else
        --without-zlib \
%endif
%if "%{with_ssl}" == "yes"
        --with-ssl=%{l_prefix} \
%else
        --without-ssl \
%endif
%if "%{with_snmp}" == "yes"
        --with-net-snmp=%{l_prefix}/bin/net-snmp-config \
%else
        --without-net-snmp \
%endif
%if "%{with_adns}" == "yes"
        --with-adns=%{l_prefix} \
%else
        --without-adns \
%endif
%if "%{with_pcre}" == "yes"
        --with-pcre=%{l_prefix} \
%else
        --without-pcre \
%endif
        --without-krb5 \
        --disable-shared \
        --enable-static \
        --disable-ipv6
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
%if "%{with_gui}" == "yes"
    ln $RPM_BUILD_ROOT%{l_prefix}/bin/wireshark $RPM_BUILD_ROOT%{l_prefix}/bin/ethereal
%endif
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

