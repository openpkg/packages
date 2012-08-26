##
##  weinre.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2012 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg  2.0.0.pre.20120629
%define       V_dist  2.0.0-pre-H41DGW8S-incubating

#   package information
Name:         weinre
Summary:      Web Inspector Remote
URL:          http://people.apache.org/~pmuellr/weinre/
Vendor:       Apache Software Foundation
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      %{V_opkg}
Release:      20120826

#   list of sources
Source0:      http://people.apache.org/~pmuellr/weinre/builds/%{V_dist}/apache-cordova-weinre-%{V_dist}-bin.tar.gz
Source1:      rc.weinre

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101
PreReq:       node

%description
    WEINRE (WEb INspector REmote) is WebKit's Web Inspector debugger,
    running remotely.

%track
    prog weinre = {
        version   = %{V_dist}
        url       = http://people.apache.org/~pmuellr/weinre/builds/
        regex     = (\d+\.\d+\.\d+-pre-.+?-incubating)
    }

%prep
    %setup -q -n apache-cordova-weinre-%{V_dist}-bin

%build

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/lib/weinre \
        $RPM_BUILD_ROOT%{l_prefix}/var/weinre

    #   install program parts
    cp -r package.json interfaces lib node_modules web \
        $RPM_BUILD_ROOT%{l_prefix}/lib/weinre/

    #   install startup executable
    %{l_shtool} install -c -m 755 \
        -e 's;#!/usr/bin/env node;#!%{l_prefix}/bin/node;g' \
        -e 's;\(, .\)lib;\1../lib/weinre/lib;g' \
        -e 's;\(, .\)node_modules;\1../lib/weinre/node_modules;g' \
        weinre $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.weinre} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/weinre'

%files -f files

%clean

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} weinre status 2>/dev/null`
    [ ".$weinre_active" = .yes ] && %{l_rc} weinre restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} weinre stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/weinre/* >/dev/null 2>&1 || true
    exit 0

