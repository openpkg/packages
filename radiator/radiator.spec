##
##  radiator.spec -- OpenPKG RPM Specification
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
Name:         radiator
Summary:      RADIUS Server
URL:          http://www.open.com.au/radiator/
Vendor:       Open System Consultants Pty Ltd
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      Commercial
Version:      3.11
Release:      20041207

#   list of sources
Source0:      http://www.open.com.au/radiator/downloads/dl.cgi/Radiator-%{version}.tgz
Source1:      http://www.open.com.au/radiator/downloads/dl.cgi/patches-%{version}/patches-%{version}.tar.gz
Source2:      radius.cfg
Source3:      radius.users
Source4:      rc.radiator
%NoSource     0
%NoSource     1

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130, perl, perl-crypto, perl-ssl
AutoReq:      no
AutoReqProv:  no

%description
    Radiator is a highly configurable and flexible Radius server that
    supports authentication by a huge range of authentication methods
    such as Flat files, DBM files, Unix password files, SQL databases,
    remote Radius servers (proxying), external programs, NT User
    Manager, Active Directory, LDAP, PAM, iPASS, GRIC, NIS+, Tacacs+,
    a wide range of ISP billing packages such as Emerald, Platypus,
    Rodopi, Hawk-i, Interbiller98, Freeside etc, your legacy user
    database etc, etc

%track
    prog radiator = {
        disabled
        comment   = "rse: radiator is a commercial product, no public download possible"
        version   = %{version}
        url       = http://www.open.com.au/radiator/downloads/index.html
        regex     = Radiator-(__VER__)\.tgz
    }

%prep
    %setup -q -n Radiator-%{version}
    %setup -q -n Radiator-%{version} -D -T -a 1

%build
    #   build package
    %{l_prefix}/bin/perl Makefile.PL \
        PERL=%{l_prefix}/bin/perl \
        FULLPERL=%{l_prefix}/bin/perl \
        PREFIX=$RPM_BUILD_ROOT%{l_prefix} \
        INSTALLDIRS=site \
        INSTALLSITELIB=$RPM_BUILD_ROOT%{l_prefix}/libexec/radiator
    %{l_make} %{l_mflags}

%install
    #   install package
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install

    #   post-adjust package
    %{l_shtool} subst \
        -e "s;@INC, \\(.\\)\\.\\(.\\);@INC, \\1%{l_prefix}/libexec/radiator\\2;g" \
        $RPM_BUILD_ROOT%{l_prefix}/bin/*
    %{l_shtool} subst \
        -e 's;\./dictionary;%{l_prefix}/etc/radiator/radius.dict;' \
        -e 's;mysecret;foo;' -e 's;mikem;bar;' -e 's;fred;baz;' \
        $RPM_BUILD_ROOT%{l_prefix}/bin/radpwtst

    #   strip down package
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/perl
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/libexec/radiator/auto

    #   install configuration files
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/radiator
    %{l_shtool} install -c -m 600 %{l_value -s -a} \
        %{SOURCE radius.cfg} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/radiator/
    %{l_shtool} install -c -m 600 %{l_value -s -a} \
        %{SOURCE radius.users} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/radiator/
    %{l_shtool} install -c -m 644 \
        dictionary \
        $RPM_BUILD_ROOT%{l_prefix}/etc/radiator/radius.dict

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.radiator} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install documentation
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/radiator
    %{l_shtool} install -c -m 644 \
        doc/* $RPM_BUILD_ROOT%{l_prefix}/share/radiator/
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/radiator/*.ps
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/radiator/install*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/radiator/history.html

    #   create additional directories
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/radiator

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/radiator/*' \
        '%dir %attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/radiator'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

