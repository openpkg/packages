##
##  libnet.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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

# FIXME: Package libnet will fail on all SVR4 platforms!
# FIXME: File src/libnet_resolve.c is broken, because it uses the function
# FIXME: gethostbyname2(3). As defined in RFC 2133 and RFC 2553,
# FIXME: gethostbyname2(3) is a function which was never standardized and
# FIXME: is since long obsolete. The new (and standard) replacement is
# FIXME: getaddrinfo(3), included in Solaris, FreeBSD, and Linux.
# FIXME: Unfortuanately, libnet doesn't use getaddrinfo(3), and is thus
# FIXME: doomed to fail increasingly with time.

#   package information
Name:         libnet
Summary:      Network Packet Assembly Library
URL:          http://www.packetfactory.net/Projects/Libnet/
Vendor:       Rafal Wojtczuk
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        Network
License:      BSD-style
Version:      1.1.0
Release:      20020820

#   list of sources
Source0:      http://www.packetfactory.net/libnet/dist/libnet-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, gcc, make
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no

%description
    Libnet is a collection of routines to help with the construction and
    handling of network packets. It provides a portable framework for
    low-level network packet shaping, handling and injection. Libnet
    features portable packet creation interfaces at the IP layer and
    link layer, as well as a host of supplementary and complementary
    functionality. Using libnet, quick and simple packet assembly
    applications can be whipped up with little effort.

%prep
    %setup -q -n Libnet-latest

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

