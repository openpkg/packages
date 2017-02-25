##
##  libnet.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg 1.2rc3
%define       V_dist 1.2-rc3

#   package information
Name:         libnet
Summary:      Network Packet Assembly Library
URL:          https://github.com/sam-github/libnet
Vendor:       Mike D. Schiffman, Sam Roberts
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Networking
License:      BSD-style
Version:      %{V_opkg}
Release:      20161222

#   list of sources
Source0:      https://github.com/sam-github/libnet/archive/libnet-%{V_dist}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, make, autoconf, automake, libtool
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Libnet is a collection of routines to help with the construction and
    handling of network packets. It provides a portable framework for
    low-level network packet shaping, handling and injection. Libnet
    features portable packet creation interfaces at the IP layer and
    link layer, as well as a host of supplementary and complementary
    functionality. Using libnet, quick and simple packet assembly
    applications can be whipped up with little effort.

%track
    prog libnet = {
        version   = %{V_dist}
        url       = https://github.com/sam-github/libnet/releases
        regex     = libnet-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n libnet-libnet-%{V_dist}

%build
    cd libnet
    sh autogen.sh
    touch doc/man/man3/libnet.3
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    (   cd libnet
        %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/bin
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/man
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

