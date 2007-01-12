##
##  squidalyser.spec -- OpenPKG RPM Package Specification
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
Name:         squidalyser
Summary:      Big Brother for Squid Logfiles
URL:          http://squidalyser.sourceforge.net
Vendor:       Simon Burns
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        JUNK
Group:        Logfile
License:      GPL
Version:      1.0b
Release:      20070112

#   list of sources
Source0:      http://squidalyser.sourceforge.net/dist/squidalyser-%{version}.tar.gz
Source1:      rc.squidalyser
Source2:      squidalyser.README
Source3:      squidalyser.passwd
Source4:      squidalyser.apache

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823, perl-db, perl-dbi::with_dbd_mysql = yes, perl-gd, perl-www
AutoReq:      no
AutoReqProv:  no

%description
    Squidalyser is a squid traffic analyser, designed to allow per-user
    scrutiny and analysis of squid logfiles. The program allows a
    non-technical user to extract information about web usage patterns,
    the type of information downloaded, the sites visited by users, the
    graphics downloaded, and the amount of information (per-byte or
    per-file) accessed. The program runs from a Unix system via a web
    browser.

%track
    prog squidalyser = {
        disabled
        comment   = "rse: JUNK class package"
        version   = %{version}
        url       = http://squidalyser.sourceforge.net/dist
        regex     = squidalyser-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    #   no-op

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
    $RPM_BUILD_ROOT%{l_prefix}/share/squidalyser/icons \
    $RPM_BUILD_ROOT%{l_prefix}/share/squidalyser/cgi-bin/Squidalyser \
    $RPM_BUILD_ROOT%{l_prefix}/sbin \
    $RPM_BUILD_ROOT%{l_prefix}/etc/squidalyser \
    $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d

    %{l_shtool} install -c -m 644 \
        icons/* $RPM_BUILD_ROOT%{l_prefix}/share/squidalyser/icons/

    %{l_shtool} install -c -m 755 \
        -e 's;/usr/bin/perl;%{l_prefix}/bin/perl;' \
        -e 's;/usr/local/squidalyser/squidalyser.conf;%{l_prefix}/etc/squidalyser/squidalyser.conf;' \
        -e '/use lib/s;/usr/local/squidalyser;%{l_prefix}/share/squidalyser/cgi-bin/Squidalyser;' \
        -e 's;/usr/local/squidalyser/template.html;%{l_prefix}/share/squidalyser/template.html;' \
        cgi-bin/* $RPM_BUILD_ROOT%{l_prefix}/share/squidalyser/cgi-bin/

    %{l_shtool} install -c -m 755 \
        -e 's;/usr/local/squidalyser/squidalyser.conf;%{l_prefix}/etc/squidalyser/squidalyser.conf;' \
        -e 's;/usr/local/squidalyser/template.html;%{l_prefix}/share/squidalyser/template.html;' \
        squidalyser/Squidalyser/* $RPM_BUILD_ROOT%{l_prefix}/share/squidalyser/cgi-bin/Squidalyser/

    %{l_shtool} install -c -m 644 \
        html/* $RPM_BUILD_ROOT%{l_prefix}/share/squidalyser/

    %{l_shtool} install -c -m 644 \
        squidalyser/template.html $RPM_BUILD_ROOT%{l_prefix}/share/squidalyser/

    %{l_shtool} install -c -m 755 \
        -e 's;/usr/bin/perl;%{l_prefix}/bin/perl;' \
        -e 's;/usr/local/squidalyser/squidalyser.conf;%{l_prefix}/etc/squidalyser/squidalyser.conf;' \
        -e 's;/usr/local/squidparse/squidalyser.conf;%{l_prefix}/etc/squidalyser/squidalyser.conf;' \
        squidalyser/squidparse.pl $RPM_BUILD_ROOT%{l_prefix}/sbin/

    %{l_shtool} install -c -m 644 \
        -e 's;/var/log/squid/access.log;%{l_prefix}/var/squid/logs/access.log;' \
        squidalyser/squidalyser.conf $RPM_BUILD_ROOT%{l_prefix}/etc/squidalyser/

    %{l_shtool} install -c -m 644 \
        sql/squid.sql $RPM_BUILD_ROOT%{l_prefix}/etc/squidalyser/

    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE squidalyser.README} \
        %{SOURCE squidalyser.passwd} \
        %{SOURCE squidalyser.apache} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/squidalyser/

    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.squidalyser} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%config %attr(444,%{l_musr},%{l_mgrp}) %{l_prefix}/etc/squidalyser/*' \
        '%config(noreplace) %attr(444,%{l_musr},%{l_mgrp}) %{l_prefix}/etc/squidalyser/squidalyser.passwd'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

