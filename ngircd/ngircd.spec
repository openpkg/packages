##
##  ngircd.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_opkg 0.10.1
%define       V_dist 0.10.1

#   package information
Name:         ngircd
Summary:      Next Generation IRC Server
URL:          http://arthur.ath.cx/~alex/ngircd/
Vendor:       Alexander Barton
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        InstantMessaging
License:      GNU
Version:      %{V_opkg}
Release:      20070506

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      ftp://ftp.berlios.de/pub/ngircd/ngircd-%{V_dist}.tar.gz
Source1:      rc.ngircd
Source2:      fsl.ngircd

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, zlib
PreReq:       OpenPKG, openpkg >= 20060823, zlib
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    ngIRCd is an Open-Source server for the Internet Relay Chat (IRC)
    It's written from scratch and not deduced from the "grandfather of
    IRC daemons", the daemon of the IRCNet.

%track
    prog ngircd = {
        version   = %{V_dist}
        url       = ftp://ftp.berlios.de/pub/ngircd/
        regex     = ngircd-(\d+(\.\d+)+)\.tar\.gz
    }

%prep
    %setup -q -n ngircd-%{V_dist}
    %{l_shtool} subst \
        -e 's;^\(docdir = $(datadir)/\)doc/\($(PACKAGE)\);\1\2;' \
        doc/Makefile.in

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O} -DPID_FILE" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}" \
    LIBS="%{l_fsl_libs}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/ngircd
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ngircd \
        $RPM_BUILD_ROOT%{l_prefix}/var/ngircd/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/ngircd/log
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    %{l_shtool} echo \
        'Welcome to ngIRCd (%{l_openpkg_release -F "OpenPKG-%%t"})' \
        >$RPM_BUILD_ROOT%{l_prefix}/etc/ngircd/ngircd.motd
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   add startup script
    cp doc/sample-ngircd.conf ngircd.conf
    %{l_shtool} install -c -m 600 \
        -e 's|;\(Listen = \).*$|\1 127.0.0.1|' \
        -e 's|;\(ServerUID = \).*$|\1 %{l_ruid}|' \
        -e 's|;\(ServerGID = \).*$|\1 %{l_rgid}|' \
        -e 's|;\(MotdFile = \).*$|\1 %{l_prefix}/etc/ngircd/ngircd.motd|' \
        -e 's|;\(PidFile = \).*$|\1 %{l_prefix}/var/ngircd/run/ngircd.pid|' \
        ngircd.conf \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ngircd/

    #   add startup script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.ngircd} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.ngircd} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.ngircd' \
        '%config %{l_prefix}/etc/ngircd/*' \
        '%attr(0755,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/ngircd' \
        '%attr(0755,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/ngircd/run' \
        '%attr(0755,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/ngircd/log' \
        '%not %dir %{l_prefix}/share/doc' \
        '%doc %{l_prefix}/share/doc/ngircd/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

