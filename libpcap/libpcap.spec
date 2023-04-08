##
##  libpcap.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_tarball 1.10.4
%define       V_subdir  1.10.4

#   package information
Name:         libpcap
Summary:      Network Packet Capture Library
URL:          http://www.tcpdump.org/
Vendor:       The Tcpdump Group
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        BASE
Group:        Capturing
License:      GPL
Version:      %{V_tarball}
Release:      20230408

#   list of sources
Source0:      http://www.tcpdump.org/release/libpcap-%{V_tarball}.tar.gz
Patch0:       libpcap.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, bison, flex
PreReq:       OpenPKG, openpkg >= 20160101

%description
    libpcap provides a portable framework for low-level network monitoring and
    system-independent interface for user-level packet capture. The libpcap
    interface supports a filtering mechanism based on the architecture in the
    BSD packet filter. On systems that don't have BPF, all packets are read
    into user-space and the BPF filters are evaluated in the libpcap library.

%track
    prog libpcap = {
        version   = %{V_tarball}
        url       = http://www.tcpdump.org/
        regex     = libpcap-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n libpcap-%{V_subdir}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    GREP="grep" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --disable-rdma \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man3
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ( cd $RPM_BUILD_ROOT%{l_prefix}/man/man3
      %{l_shtool} move -e '*.3pcap' '%1.3'
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

