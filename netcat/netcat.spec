##
##  netcat.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         netcat
Summary:      TCP/IP Swiss Army Knife
URL:          http://www.atstake.com/research/tools/#network_utilities
Vendor:       @stake Research
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Network
License:      no restrictions
Version:      1.10
Release:      20040602

#   list of sources
Source0:      http://www.atstake.com/research/tools/nc110.tgz
Source1:      nc.1

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    A simple Unix utility which reads and writes data across network
    connections using TCP or UDP protocol. It is designed to be a
    reliable "back-end" tool that can be used directly or easily driven
    by other programs and scripts. At the same time it is a feature-rich
    network debugging and exploration tool, since it can create almost
    any kind of connection you would need and has several interesting
    built-in capabilities.

%track
    prog netcat = {
        version   = 110
        url       = http://www.atstake.com/research/tools/network_utilities/
        regex     = nc(__VER__)\.tgz
    }

%prep
    %setup -q -c /netcat-%{version}
    %{l_shtool} subst -e 's;#define HAVE_BIND;#undef HAVE_BIND;g' netcat.c
    %{l_shtool} subst -e 's;STATIC=[^ ]*;;' Makefile

%build
    os=generic
    case "%{l_platform -t}" in
        *-sunos*   ) os=solaris ;;
        *-linux*   ) os=linux   ;;
        *-freebsd* ) os=freebsd ;;
        *-netbsd*  ) os=netbsd  ;;
    esac
    %{l_make} %{l_mflags} $os

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 nc $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 %{SOURCE nc.1} \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

