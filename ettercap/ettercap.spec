##
##  ettercap.spec -- OpenPKG RPM Specification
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
Name:         ettercap
Summary:      Switched Ethernet Capturing Tool
URL:          http://ettercap.sourceforge.net/
Vendor:       A. Ornaghi & M. Valleri
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      GPL
Version:      0.7.0
Release:      20040706

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/ettercap/ettercap-NG-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  ncurses, openssl, pcre, libiconv, libnet, libpcap
PreReq:       ncurses, openssl, pcre, libiconv, libnet, libpcap
AutoReq:      no
AutoReqProv:  no

%description
     Ettercap is a multipurpose sniffer/interceptor/logger for switched
     LANs. It supports active and passive dissection of many protocols
     (even ciphered ones) and includes many feature for network and host
     analysis.

%track
    prog ettercap = {
        comment   = "rse: notice: 0.6.11 is written 0.6.b by the vendor!"
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/ettercap/
        regex     = ettercap-NG-(\d+\.\d+\.[\da-z]+)\.tar\.gz
        transform = "s/^(\\d+\\.\\d+\\.)([a-z])$/$1.sprintf(\"%d\",10+(ord($2)-ord('a')))/e; $_"
    }

%prep
    %setup -q -n ettercap-NG-%{version}

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lpanel -lmenu -lform -lncurses" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/ettercap \
        --with-libpcap=%{l_prefix} \
        --with-libnet=%{l_prefix} \
        --with-openssl=%{l_prefix} \
        --with-libpcre=%{l_prefix} \
        --with-iconv=%{l_prefix} \
        --with-libncurses=%{l_prefix} \
        --disable-gtk \
        --disable-debug \
        --enable-plugins
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/ettercap/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

