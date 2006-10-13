##
##  sipsak.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg   0.9.6.1
%define       V_dist   0.9.6-1
%define       V_subdir 0.9.6

#   package information
Name:         sipsak
Summary:      SIP Swiss Army Knife
URL:          http://www.sipsak.org/
Vendor:       Nils Ohlmeier
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        VoIP
License:      GPL
Version:      %{V_opkg}
Release:      20061013

#   list of sources
Source0:      http://download.berlios.de/sipsak/sipsak-%{V_dist}.tar.gz
Patch0:       sipsak.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  openssl, getopt, ruli, liboop
PreReq:       openssl, getopt, ruli, liboop
AutoReq:      no
AutoReqProv:  no

%description
    Sipsak is a small comand line tool for developers and administrators
    of Session Initiation Protocol (SIP) applications. It can be used
    for some simple tests on SIP applications and devices, including
    sending OPTIONS requests, sending text files with SIP requests,
    traceroute, user location test, flooding test, etc.

%track
    prog sipsak = {
        version   = %{V_dist}
        url       = http://developer.berlios.de/project/showfiles.php?group_id=485
        regex     = sipsak-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n sipsak-%{V_subdir}
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;\(ruli_incdirs\)=.*;\1=%{l_prefix}/include/ruli;' \
        -e 's;\(ruli_libdirs\)=.*;\1=%{l_prefix}/lib;' \
        configure
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags ruli}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lruli -loop" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-gnutls
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

