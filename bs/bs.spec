##
##  bs.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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

#   pakckage version

%define       V_version 0.97
%define       V_patch   p2

#   package information
Name:         bs
Summary:      Big Sister
URL:          http://bigsister.graeff.com/
Vendor:       Thomas Aeby
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Network
License:      GNU 
Version:      %{V_version}%{V_patch}
Release:      20030226

#   list of sources
Source0:      http://easynews.dl.sorceforge.net/sourceforge/bigsister/big-sister-%{version}.tar.gz
Source1:      rc.bs
Source2:      bsapache.conf
Source3:      bsapachectl

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, perl
PreReq:       OpenPKG, openpkg >= 20020206, perl
AutoReq:      no
AutoReqProv:  no

%description
    Big Sister is a clone of Sean MacGuire's Big Brother. Its primary functions are:
    * monitor networked systems
    * provide a simple view of the current network status
    * generate alarms on status changes
    * generate a history of status changes
    * interoperate with other Big Sister or Big Brother instances or 
      foreign network monitors (such as HP Openview)

%prep
    %setup -q -n bs-%{V_version}

	%{l_shtool} subst \
			-e '33s# *-I\([^ |]*\)#\\nuse lib q{\1};#g' \
		Makefile

    %{l_shtool} subst \
       -e 's;chmod;true;' \
       -e 's;chown;true;' \
    install.sh

	%{l_shtool} subst \
		-e 's;main::root/adm/;main::root/var/;' \
		common.pm

%build

%install
    rm -rf $RPM_BUILD_ROOT

    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/bs/cgi \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/var/bs \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/alt_contentsicons \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/bigbro13 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/bsdoc \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/default \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/frames \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/static_lamps \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/structured_bg \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/title_in_table \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/twocolumn \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/webadmin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/white_bg

     %{l_shtool} install -c -m 755 \
        skins/alt_contentsicons/* $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/alt_contentsicons

     %{l_shtool} install -c -m 755 \
        skins/bigbro13/* $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/bigbro13

     %{l_shtool} install -c -m 755 \
        skins/bsdoc/* $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/bsdoc

     %{l_shtool} install -c -m 755 \
        skins/default/* $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/default

     %{l_shtool} install -c -m 755 \
        skins/frames/* $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/frames

     %{l_shtool} install -c -m 755 \
        skins/static_lamps/* $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/static_lamps

     %{l_shtool} install -c -m 755 \
        skins/structured_bg/* $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/structured_bg

     %{l_shtool} install -c -m 755 \
        skins/title_in_table/* $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/title_in_table

     %{l_shtool} install -c -m 755 \
        skins/twocolumn/* $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/twocolumn

     %{l_shtool} install -c -m 755 \
        skins/webadmin/* $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/webadmin

     %{l_shtool} install -c -m 755 \
        skins/white_bg/* $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/www/skins/white_bg

    make install \
        DEST=$RPM_BUILD_ROOT%{l_prefix}/libexec/bs \
		PERL=%{l_prefix}/bin/perl \
		CGIPATH=/bs-cgi \
        WEBROOT=%{prefix}/share/bs \
		EXEC=%{l_prefix}/libexec/bs

	#    move var to var
	rmdir $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/var
	ln -s  \
		 %{l_prefix}/var/bs \
		 $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/var

    #    we are not on win 32. remove eventlog 
    rm $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/uxmon/Config/eventlog
    rm $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/uxmon/Config/logfile

    #    install rc file
    %{l_shtool} install -c -m 755 \
         -e 's;@l_prefix@;%{l_prefix};g' \
         -e 's;@l_rusr@;%{l_rusr};g' \
         -e 's;@l_bsdir@;%{l_prefix}/libexec/bs;g' \
          %{SOURCE rc.bs} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #    install apache environment

    #   apachectl wrapper
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/tools
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE bsapachectl} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/tools/

    #   apache config
    l_hostname=`%{l_shtool} echo -e %h`
    l_domainname=`%{l_shtool} echo -e %d | cut -c2-`
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_rusr@;%{l_rusr};g' \
        -e 's;@l_rgrp@;%{l_rgrp};g' \
        -e 's;@l_hostname@;${l_hostname};g' \
        -e 's;@l_domainame@;${l_domainname};g' \
        %{SOURCE bsapache.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bs/etc

    #   apache data
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/bs/run
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/bs/log

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%attr(0755,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/bs' 
   
%files -f files


%clean
    rm -rf $RPM_BUILD_ROOT

%preun
    if [ $1 -eq 0 ]; then
        $RPM_INSTALL_PREFIX/etc/rc bs stop
        rm -f $RPM_INSTALL_PREFIX/var/bs/log/*
        rm -f $RPM_INSTALL_PREFIX/var/bs/run/*
    fi

