##
##  git-apache.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         git-apache
Summary:      Git Source Revision Control System (Apache Integration)
URL:          http://git-scm.com/
Vendor:       OpenPKG Foundation e.V.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        SCM
License:      MIT
Version:      20161022
Release:      20161022

#   list of sources
Source0:      git-apache.conf
Source1:      git-apache.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101
PreReq:       OpenPKG, openpkg >= 20140101
PreReq:       git, apache

%description
    This is the Apache integration for Git.

%track

%prep
    %setup -q -T -c

%build

%install
    #   install utility program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE git-apache.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/git-apache

    #   install Apache configuration file
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE git-apache.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d/git-apache.conf

    #   create runtime directories
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/git-apache/dat \
        $RPM_BUILD_ROOT%{l_prefix}/var/git-apache/etc \
        $RPM_BUILD_ROOT%{l_prefix}/var/git-apache/log

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/apache/apache.d/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/git-apache/*'

%files -f files

%clean

%post
    if [ $1 -eq 1 ]; then
        #   after install, generate bare Git repository
        $RPM_INSTALL_PREFIX/sbin/git-apache create example
        $RPM_INSTALL_PREFIX/sbin/git-apache passwd example example example committer

        #   after install, restart Apache
        eval `%{l_rc} apache status 2>/dev/null`
        [ ".$apache_active" = .yes ] && %{l_rc} apache restart
    elif [ $1 -eq 2 ]; then
        #   after upgrade, restart Apache
        eval `%{l_rc} apache status 2>/dev/null`
        [ ".$apache_active" = .yes ] && %{l_rc} apache restart
    fi
    exit 0

%postun
    if [ $1 -eq 0 ]; then
        #   after erase, restart Apache
        eval `%{l_rc} apache status 2>/dev/null`
        [ ".$apache_active" = .yes ] && %{l_rc} apache restart

        #   after erase, remove log files
        rm -rf $RPM_INSTALL_PREFIX/var/git-apache/dat/* >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/var/git-apache/etc/* >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/var/git-apache/log/* >/dev/null 2>&1 || true
    fi
    exit 0

