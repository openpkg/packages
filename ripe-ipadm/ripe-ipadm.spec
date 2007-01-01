##
##  ripe-ipadm.spec -- OpenPKG RPM Package Specification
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
Name:         ripe-ipadm
Summary:      IP Administration Tools Collection
URL:          http://ipweb.eu.cw.net/
Vendor:       Cable & Wireless
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        WHOIS
License:      Commercial
Version:      0.7.2
Release:      20061013

#   list of sources
Source0:      ftp://ipadm0.eu.cw.net/ipadmin/ipadmin-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl, bash, perl-net, ripe-asused
PreReq:       OpenPKG, openpkg >= 20040130, perl, bash, perl-net, ripe-asused
AutoReq:      no
AutoReqProv:  no

%description
    The ripe-ipadm consists of tools and utilities for IP network
    administration, meant to be used with a RIPE IP administration
    framework such as provided by the RIPE Whois database software
    package.

%track
    prog ripe-ipadm = {
        version   = %{version}
        url       = ftp://ipadm0.eu.cw.net/ipadmin/
        regex     = ipadmin-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n ipadmin-%{version}
    %{l_shtool} subst \
        -e 's;@confdir@;%{l_prefix}/etc/ripe-dbase;g' \
        parsewrap.sh

%build
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        SHTOOL=%{l_shtool} \
        PERL=%{l_prefix}/bin/perl \
        BASH=%{l_prefix}/bin/bash \
        DESTDIR=$RPM_BUILD_ROOT \
        prefix=%{l_prefix} \
        sysconfdir=%{l_prefix}/etc/ripe-ipadm \
        localstatedir=%{l_prefix}/var/ripe-ipadm
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/ripe-ipadm/*.conf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

