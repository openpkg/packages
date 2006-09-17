##
##  dynamips.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         dynamips
Summary:      Cisco 7200 Simulator
URL:          http://www.ipflow.utc.fr/dynamips/
Vendor:       Fabien Devaux, Christophe Fillot, MtvE
Packager:     OpenPKG
Distribution: OpenPKG
Class:        JUNK
Group:        Network
License:      GPL
Version:      0.2.5
Release:      20060917

#   list of sources
Source0:      http://www.ipflow.utc.fr/dynamips/dynamips-%{version}.tar.gz
Patch0:       dynamips.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, libelf, libpcap
PreReq:       OpenPKG, openpkg >= 20040130, libelf, libpcap
AutoReq:      no
AutoReqProv:  no

%description
    dynamips is Cisco 7200 simulator.

%track
    prog dynamips = {
        version   = %{version}
        url       = http://www.ipflow.utc.fr/dynamips/
        regex     = dynamips-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p1

%build
    CFLAGS="%{l_cppflags}" \
    PCAP_LIB="%{l_ldflags} %{l_prefix}/lib/libpcap.a" \
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
      dynamips $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
      nvram_export $RPM_BUILD_ROOT%{l_prefix}/bin/
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

