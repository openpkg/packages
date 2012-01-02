##
##  webdis.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         webdis
Summary:      Redis HTTP Interface
URL:          http://webd.is/
Vendor:       Nicolas Favre-Félix
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      BSD
Version:      20110223
Release:      20110223

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/webdis/webdis-%{version}.tar.gz
Source1:      rc.webdis
Source2:      webdis.json
Patch0:       webdis.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  libevent
PreReq:       libevent

%description
    Webdis is a simple HTTP server which forwards commands to Redis
    and sends the reply back using a format of your choice. Accessing
    /COMMAND/arg0/arg1/.../argN[.ext] on Webdis executes the command on
    Redis and returns the response; the reply format can be changed with
    the optional extension (.json, .txt…)

%track
    prog webdis = {
        version   = %{version}
        url       = http://download.openpkg.org/components/versioned/webdis/
        regex     = webdis-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n webdis
    %patch -p0

%build
    %{l_make} %{l_mflags -O} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O} %{l_cppflags}" \
        LDFLAGS="%{l_ldflags}"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/webdis \
        $RPM_BUILD_ROOT%{l_prefix}/var/webdis/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/webdis/log
    %{l_shtool} install -c -s -m 755 \
        webdis $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.webdis} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE webdis.json} $RPM_BUILD_ROOT%{l_prefix}/etc/webdis/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/webdis/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/webdis/*'

%files -f files

%clean

