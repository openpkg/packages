##
##  dynamips.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         dynamips
Summary:      Cisco 7200 Simulator
URL:          http://www.ipflow.utc.fr/index.php/Cisco_7200_Simulator
Vendor:       F. Devaux, C. Fillot, MtvE
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Emulator
License:      GPL
Version:      0.2.7
Release:      20070526

#   list of sources
Source0:      http://www.ipflow.utc.fr/dynamips/dynamips-%{version}.tar.gz
Patch0:       dynamips.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libelf, libpcap
PreReq:       libelf, libpcap
AutoReq:      no
AutoReqProv:  no

%description
    DynaMIPS is a Cisco 7200 (and 3600) series hardware simulator. It
    works by emulating the MIPS64 CPU sufficiently enough to run the
    Cisco IOS. It requires a licensed Cisco IOS image and is intended
    for training purposes only.

%track
    prog dynamips = {
        version   = %{version}
        url       = http://www.ipflow.utc.fr/dynamips/
        regex     = dynamips-(\d+(\.\d+)+)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    export CC="%{l_cc}"
    export CFLAGS="%{l_cppflags}"
    export PCAP_LIB="%{l_ldflags} -lpcap -lelf"
    export DYNAMIPS_ARCH=nojit
    case "%{l_platform -p}" in
        ix86-*  ) DYNAMIPS_ARCH=x86    ;;
        amd64-* ) DYNAMIPS_ARCH=x86_64 ;;
    esac
    #   simple hack cause of broken Makefile in 0.2.7
    %{l_make} %{l_mflags -O} {mips64,ppc32}_microcode_dump.inc
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        dynamips nvram_export $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        dynamips.1 nvram_export.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

