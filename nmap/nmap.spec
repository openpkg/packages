##
##  nmap.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         nmap
Summary:      Network Mapping Tool
URL:          http://www.insecure.org/nmap/
Vendor:       Fyodor
Packager:     OpenPKG
Distribution: OpenPKG
Class:        BASE
Group:        Network
License:      GPL
Version:      3.81
Release:      20050616

#   list of sources
Source0:      http://www.insecure.org/nmap/dist/nmap-%{version}.tgz
Patch0:       nmap.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20050615, make, gcc, bison, flex
PreReq:       OpenPKG, openpkg >= 20050615
BuildPreReq:  libpcap, openssl, getopt
PreReq:       libpcap, openssl, getopt
AutoReq:      no
AutoReqProv:  no

%description
    Nmap is a utility for network exploration or security auditing.
    It supports ping scanning (determine which hosts are up), many
    port scanning techniques (determine what services the hosts are
    offering), and TCP/IP fingerprinting (remote host operating
    system identification). Nmap also offers flexible target and
    port specification, decoy/stealth scanning, sunRPC scanning, and
    more. Most UNIX and Windows platforms are supported in both GUI
    and command-line modes. Several popular handheld devices are also
    supported, including the Sharp Zaurus and the iPAQ.

%track
    prog nmap = {
        version   = %{version}
        url       = http://www.insecure.org/nmap/dist/
        regex     = nmap-(\d+\.\d+)\.tgz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;/usr/local/;%{l_prefix}/;g' \
        configure */configure
    %{l_shtool} subst \
        -e 's;\(socklen_t int\);\1 size_t;g' \
        aclocal.m4 \
        configure
    cp %{l_shtool} .
    %{l_shtool} subst \
        -e 's; -c -m 755 nmap -s ; -c -m 755 -s nmap ;' \
        Makefile.in

%build
    cppflags="%{l_cppflags}"
    case "%{l_platform -t}" in
        *-sunos5.6 ) cppflags="$cppflags -D_XPG4_2" ;;
    esac
    ( echo "ac_cv_prog_CXXPROG=\"%{l_cxx}\""
    ) >config.cache
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O} $cppflags" \
    CXXFLAGS="%{l_cxxflags -O} $cppflags" \
    CPPFLAGS="$cppflags" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --with-libpcap=%{l_prefix} \
        --with-openssl=%{l_prefix} \
        --without-nmapfe
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install prefix=$RPM_BUILD_ROOT%{l_prefix}
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gnome
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

