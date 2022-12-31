##
##  wireshark.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
Summary:      Network Sniffer & Decoder
URL:          http://www.wireshark.org/
Vendor:       Gerald Combs et al.
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        PLUS
Group:        Networking
License:      GPL
Version:      2.6.6
Release:      20190216

#   list of sources
Source0:      https://1.eu.dl.wireshark.org/src/wireshark-%{version}.tar.xz
Patch0:       wireshark.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  libpcap, openssl, zlib, geoip, ares
PreReq:       libpcap, openssl, zlib, geoip, ares

%description
    Wireshark is the world's foremost network protocol analyzer. It
    lets you capture and interactively browse the traffic running on a
    computer network. It is the de facto (and often de jure) standard
    across many industries and educational institutions. Notice: this
    OpenPKG package contains only the command-line interface based tools
    of Wireshark.

%track
    prog wireshark = {
        version   = %{version}
        url       = http://www.wireshark.org/download.html
        regex     = wireshark-(\d+\.\d+\.\d+)\.tar\.xz
    }

%prep
    %setup -q
    %patch -p0

%build
    %{l_shtool} subst -e 's;-Werror;;g' \
        configure \
        Makefile.in */Makefile.in
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lstdc++" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --disable-wireshark \
        --with-pcap=%{l_prefix} \
        --with-zlib=%{l_prefix} \
        --with-ssl=%{l_prefix} \
        --with-c-ares=%{l_prefix} \
        --with-geoip=%{l_prefix} \
        --without-lua \
        --without-portaudio \
        --without-libcap \
        --without-gcrypt \
        --without-qt \
        --without-gtk3 \
        --without-libsmi \
        --without-krb5 \
        --without-adns \
        --without-python \
        --without-libssh \
        --disable-shared \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/charset.alias
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/wireshark/radius
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/wireshark
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

