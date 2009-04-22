##
##  conman.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         conman
Summary:      Console Manager
URL:          http://home.gna.org/conman/
Vendor:       Chris Dunlap
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Network
License:      GPL
Version:      0.2.4.1
Release:      20090422

#   list of sources
Source0:      http://download.gna.org/conman/%{version}/conman-%{version}.tar.bz2
Source1:      rc.conman
Source2:      conman.conf

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    ConMan is a serial console management program designed to support a
    large number of console devices and simultaneous users. It supports
    local serial devices, remote terminal servers (via the Telnet
    protocol), Unix domain sockets, and external processes (e.g., using
    Expect to control connections over telnet, ssh, or ipmi-sol). Its
    features include: logging (and optionally timestamping) console
    device output to file; connecting to consoles in monitor (R/O)
    or interactive (R/W) mode; allowing clients to share or steal
    console write privileges and broadcasting client output to multiple
    consoles.

%track
    prog conman = {
        version   = %{version}
        url       = http://download.gna.org/conman/
        regex     = >(\d+\.\d+\.\d+(\.d\d+)?)/
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/conman \
        --mandir=%{l_prefix}/man
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/etc/conman/logrotate.d
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/etc/conman/init.d
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/etc/conman/default
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE conman.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/conman/
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.conman} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/conman
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/conman/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/conman'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

