##
##  gift-ares.spec -- OpenPKG RPM Package Specification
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

#   FIXME: rse: once 0.2.3 is released, switch back to official tarball!

#   package information
Name:         gift-ares
Summary:      The giFT Internet File Sharing (Ares P2P Protocol Plugin)
URL:          http://gift-ares.berlios.de/
Vendor:       M. Kern et al.
Packager:     OpenPKG
Distribution: OpenPKG
Class:        PLUS
Group:        Network
License:      GPL
Version:      0.2.2
Release:      20051114

#   list of sources
#   Source0:  http://download.berlios.de/gift-ares/gift-ares-%{version}.tar.gz
Source0:      ftp://ftp.openpkg.org/sources/CPY/gift/gift-ares-CVS-20051114.tar.gz
Patch0:       gift-ares.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, libtool, pkgconfig, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  gift
PreReq:       gift
AutoReq:      no
AutoReqProv:  no

%description
    giFT is an Internet File Sharing platform consisting of a server
    framework plus Peer-To-Peer (P2P) network backends to which giFT
    frontends can connect remotely.

    This package is the giFT Server Plugin for the Ares P2P protocol
    as used by the Ares networks. Ares is derived from the Gnutella
    protocol.

%track
    prog gift-ares = {
        version   = %{version}
        url       = http://developer.berlios.de/project/showfiles.php?group_id=2648
        regex     = gift-ares-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n gift-ares
    %patch -p0
    %{l_shtool} subst \
        -e 's;@GIFT_LIBS@;;' \
        lib/Makefile.in

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-debug \
        --enable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

