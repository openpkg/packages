##
##  ss5.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   FIXME: rse: run-command and configuration still missing

#   package version
%define       V_opkg   3.7.9.1
%define       V_dist   3.7.9-1
%define       V_subdir 3.7.9

#   package information
Name:         ss5
Summary:      SOCKS Server
URL:          http://ss5.sourceforge.net/
Vendor:       Matteo Ricchetti
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Network
License:      GPL
Version:      %{V_opkg}
Release:      20100111

#   list of sources
Source0:      http://switch.dl.sourceforge.net/ss5/ss5-%{V_dist}.tar.gz
Patch0:       ss5.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  openldap, openssl
PreReq:       openldap, openssl
AutoReq:      no
AutoReqProv:  no

%description
    SS5 is a SOCKS server that implements the SOCKS v4 and v5 protocols.

%track
    prog ss5 = {
        version   = %{version}
        url       = http://sourceforge.net/projects/ss5/files/
        regex     = ss5-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n ss5-%{V_subdir}
    %patch -p0

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lldap -llber -lssl -lcrypto" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-configfile="%{l_prefix}/etc/ss5/ss5.cfg" \
        --with-passwordfile="%{l_prefix}/etc/ss5/ss5.passwd" \
        --with-logfile="%{l_prefix}/var/ss5/ss5.log" \
        --with-profilepath="%{l_prefix}/var/ss5/profile" \
        --with-libpath="%{l_prefix}/libexec" \
        --with-tracepath="%{l_prefix}/var/ss5/trace" \
        --with-defaultaddr="127.0.0.1" \
        --with-defaultuser="%{l_nusr}" \
        --with-confpathbase="%{l_prefix}/etc" \
        --with-binpathbase="%{l_prefix}/bin" \
        --with-docpathbase="%{l_prefix}/share" \
        --with-manpathbase="%{l_prefix}/man" \
        --with-logpathbase="%{l_prefix}/var" \
        --with-tracepathbase="%{l_prefix}/var"
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install dst_dir=$RPM_BUILD_ROOT%{l_prefix}
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/ss5/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

