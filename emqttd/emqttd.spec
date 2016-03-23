##
##  emqttd.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_base  0.17.1
%define       V_snap  20160323

#   package information
Name:         emqttd
Summary:      Massively Scalable MQTT Broker
URL:          http://emqtt.io/
Vendor:       Feng Lee
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MIT
Version:      %{V_base}.%{V_snap}
Release:      20160323

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/emqttd/emqttd-%{V_snap}.tar.xz
Source1:      emqttd.txt
Source2:      rc.emqttd
Patch0:       emqttd.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, erlang, git
PreReq:       OpenPKG, openpkg >= 20140101

%description
    emqttd is a massively scalable and clusterable MQTT broker
    written in Erlang/OTP. emqttd support MQTT V3.1/V3.1.1 protocol
    specification with extended features.

%track
    prog emqttd:base = {
        version   = %{V_base}
        url       = http://emqtt.io/downloads
        regex     = emqttd-source-(__VER__)-beta
    }
    prog emqttd:snap = {
        version   = %{V_snap}
        url       = http://download.openpkg.org/components/versioned/emqttd/
        regex     = emqttd-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n emqttd
    %patch -p0

%build
    #   remove empty plugin dirs
    rm -rf plugins/emqttd_plugin_mysql
    rm -rf plugins/emqttd_plugin_pgsql
    rm -rf plugins/emqttd_plugin_template
    rm -rf plugins/emqttd_recon

    #   build program
    %{l_make} %{l_mflags} dist

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/emqttd \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/emqttd \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/emqttd/var \
        $RPM_BUILD_ROOT%{l_prefix}/var/emqttd/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/emqttd/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/emqttd/data \
        $RPM_BUILD_ROOT%{l_prefix}/var/emqttd/data/mnesia

    #   install program
    cp -rp rel/emqttd/* \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/emqttd/

    #   provide wrapper scripts for executables
    for bin in emqttd emqttd_ctl emqttd_top; do
        ( echo "#!/bin/sh"
          echo "exec %{l_prefix}/libexec/emqttd/bin/$bin \${1+\"\$@\"}"
        ) >$bin
        %{l_shtool} install -c -m 755 \
            $bin $RPM_BUILD_ROOT%{l_prefix}/bin/$bin
    done

    #   provide default configuration
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/libexec/emqttd/etc
    ln -s ../../etc/emqttd \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/emqttd/etc
    for name in `grep "^<file" %{SOURCE emqttd.txt} | sed -e 's;^.*name=";;' -e 's;".*$;;'`; do
        name_escaped=`echo "$name" | sed -e 's;/;\\\\/;g'`
        ( echo ""; cat %{SOURCE emqttd.txt}; echo "" ) |\
            sed -e "1,/^<file name=\"$name_escaped\">/d" -e "/<\/file>/,\$d" >tmp.txt
        %{l_shtool} install -c -m 644 %{l_value -s -a} \
            tmp.txt $RPM_BUILD_ROOT%{l_prefix}/etc/emqttd/$name
    done

    #   redirect log directory
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/libexec/emqttd/log
    ln -s ../../var/emqttd/log \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/emqttd/log

    #   redirect var directory
    mv  $RPM_BUILD_ROOT%{l_prefix}/libexec/emqttd/data/loaded_plugins \
        $RPM_BUILD_ROOT%{l_prefix}/var/emqttd/data/
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/libexec/emqttd/data
    ln -s ../../var/emqttd/data \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/emqttd/data
    ln -s ../../../var/emqttd/data \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/emqttd/var/data

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.emqttd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%config %{l_prefix}/etc/emqttd/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/emqttd/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/emqttd/*/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} emqttd status 2>/dev/null`
        [ ".$emqttd_active" = .yes ] && %{l_rc} emqttd restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove log files
        %{l_rc} emqttd stop 2>/dev/null
        rm -rf $RPM_INSTALL_PREFIX/var/emqttd/log/*  >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/emqttd/run/*  >/dev/null 2>&1 || true
    fi
    exit 0

