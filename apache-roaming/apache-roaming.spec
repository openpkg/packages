##
##  apache-roaming.spec -- OpenPKG RPM Package Specification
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
Name:         apache-roaming
Summary:      Apache Extension: Client IP Transparency
URL:          http://www.klomp.org/mod_roaming/
Vendor:       ?
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      BSD
Version:      2.0.0
Release:      20081230

#   list of sources
Source0:      http://www.klomp.org/mod_roaming/mod_roaming-%{version}.tar.gz
Source1:      apache-roaming.conf

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  apache, apr
PreReq:       apache, apr
AutoReq:      no
AutoReqProv:  no

%description
    ?

%track
    prog apache-roaming = {
        version   = %{version}
        url       = http://www.klomp.org/mod_roaming/
        regex     = mod_roaming-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n mod_roaming-%{version}

%build
    #   build module
    %{l_prefix}/sbin/apxs -c mod_roaming.c

%install
    rm -rf $RPM_BUILD_ROOT

    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/apache \
        $RPM_BUILD_ROOT%{l_prefix}/var/apache/run/apache.roaming

    #   install module and default configuration
    %{l_shtool} install -c -m 755 \
        .libs/mod_roaming.so \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/apache/mod_roaming.so
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE apache-roaming.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/apache/apache.d/apache-roaming.conf' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/apache/run/apache.roaming'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} apache status 2>/dev/null`
    [ ".$apache_active" = .yes ] && %{l_rc} apache restart
    exit 0

