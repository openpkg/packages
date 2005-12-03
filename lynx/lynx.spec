##
##  lynx.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_file 2-8-5
%define       V_real 2.8.5
%define       V_pl   5

#   package information
Name:         lynx
Summary:      Interactive Full-Screen Client for HTTP/HTTPS/FTP Protocols
URL:          http://lynx.isc.org/
Vendor:       Internet Software Consortium
Packager:     OpenPKG
Distribution: OpenPKG
Class:        BASE
Group:        Web
License:      BSD
Version:      %{V_real}.%{V_pl}
Release:      20051203

#   list of sources
Source0:      http://lynx.isc.org/release/lynx%{V_real}.tar.bz2
Patch0:       lynx.patch
Patch1:       http://lynx.isc.org/release/patches/%{V_real}rel.2.patch.gz
Patch2:       http://lynx.isc.org/release/patches/%{V_real}rel.3.patch.gz
Patch3:       http://lynx.isc.org/release/patches/%{V_real}rel.4.patch.gz
Patch4:       http://lynx.isc.org/release/patches/%{V_real}rel.5.patch.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  slang >= 2.0, zlib, openssl
PreReq:       slang >= 2.0, zlib, openssl
AutoReq:      no
AutoReqProv:  no

%description
    Lynx is a text browser for the World Wide Web.

%track
    prog lynx = {
        version   = %{V_real}
        url       = http://lynx.isc.org/release/
        regex     = lynx(__VER__)\.tar\.bz2
    }
    prog lynx:patch = {
        version   = %{V_pl}
        url       = http://lynx.isc.org/release/patches/
        regex     = __VER__rel\.(\d+)\.patch\.gz
    }

%prep
    %setup -q -n lynx%{V_file}
    %patch -p0
    %patch -p1 -P 1 2 3 4

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/lynx \
        --libdir=%{l_prefix}/etc/lynx \
        --disable-trace \
        --disable-nls \
        --with-screen=slang \
        --with-ssl=%{l_prefix} \
        --enable-default-colors \
        --enable-prettysrc \
        --enable-read-eta \
        --enable-scrollbar \
        --with-zlib
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* 2>/dev/null || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%config %{l_prefix}/etc/lynx/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

