##
##  sudo.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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

#   package options
%ifndef       with_pam
%define       with_pam    no
%endif

#   package information
Name:         sudo
Summary:      Flexible Switch User Command
URL:          http://www.sudo.ws/
Vendor:       Todd Miller
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        System
License:      BSD
Version:      1.6.6
Release:      20020916

#   list of sources
Source0:      ftp://ftp.courtesan.com/pub/sudo/sudo-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, MTA
PreReq:       OpenPKG, openpkg >= 20020206, MTA
%if "%{with_pam}" == "yes"
BuildPreReq:  PAM
PreReq:       PAM
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Sudo (superuser do) allows a system administrator to give certain
    users (or groups of users) the ability to run some (or all) commands
    as root or another user while logging the commands and arguments.

    Options: 
    --define 'with_pam %{with_pam}'

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
%if "%{with_pam}" == "yes"
    CPPFLAGS="-I`%{l_prefix}/etc/rc --query pam_incdir`" \
    LDFLAGS="-L`%{l_prefix}/etc/rc --query pam_libdir`" \
%endif
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/sudo \
        --with-logpath=%{l_prefix}/var/sudo/log/sudo.log \
        --with-logging=file \
        --with-sudoers-mode=0400 \
        --with-sudoers-uid=0 \
        --with-sudoers-gid=%{l_muid} \
        --with-sendmail=%{l_prefix}/sbin/sendmail \
        --with-ignore-dot \
%if "%{with_pam}" == "yes"
        --with-pam \
%endif
        --enable-shell-sets-home \
        --disable-root-sudo \
        --with-env-editor \
        --disable-path-info \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/sudo/log/
    %{l_shtool} subst \
        -e "s;-m 4111;-m 4511;" \
        -e "s;-m 0111;-m 0511;" \
        Makefile
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        sysconfdir=$RPM_BUILD_ROOT%{l_prefix}/etc/sudo \
        install_uid=`%{l_shtool} echo -e %u` \
        install_gid=`%{l_shtool} echo -e %g` \
        sudoers_uid=`%{l_shtool} echo -e %u` \
        sudoers_gid=`%{l_shtool} echo -e %g`
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(4111,root,%{l_mgrp}) %{l_prefix}/bin/sudo' \
        '%attr(0111,root,%{l_mgrp}) %{l_prefix}/sbin/visudo' \
        '%config %attr(0400,root,%{l_mgrp}) %{l_prefix}/etc/sudo/sudoers'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
%if "%{with_pam}" == "yes"
    #   add PAM configuration entry
    if [ $1 -eq 1 ]; then
        $RPM_INSTALL_PREFIX/sbin/pamtool --add --smart --name=sudo
    fi
%endif

%preun
%if "%{with_pam}" == "yes"
    #   remove PAM configuration entry
    if [ $1 -eq 0 ]; then
        $RPM_INSTALL_PREFIX/sbin/pamtool --remove --smart --name=sudo
    fi
%endif

