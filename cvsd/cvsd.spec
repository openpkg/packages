##
##  cvsd.spec -- OpenPKG RPM Specification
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

#   package information
Name:         cvsd
Summary:      CVS PServer Daemon
URL:          http://tiefighter.et.tudelft.nl/~arthur/cvsd/
Vendor:       Arthur de Jong
Packager:     The OpenPKG Project
Distribution: OpenPKG [PLUS]
Group:        SCM
License:      GPL
Version:      0.9.11
Release:      20020825

#   list of sources
Source0:      http://tiefighter.et.tudelft.nl/~arthur/cvsd/cvsd-%{version}.tar.gz
Source1:      cvsd.conf
Source2:      rc.cvsd
Patch0:       cvsd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, cvs, gcc
PreReq:       OpenPKG, openpkg >= 20020206, cvs
AutoReq:      no
AutoReqProv:  no

%description
    cvsd is a wrapper program for cvs in pserver mode. It will run
    'cvs pserver' under a special uid/gid in a chroot jail. cvsd is
    run as a daemon and is controlled through a configuration file. It
    is relatively easy to configure and tools are provided for setting
    up a rootjail. This server can be useful if you want to run a
    public cvs pserver. You should however be aware of the security
    limitations of running a cvs pserver. If you want any kind of
    authentication you should really consider using secure shell as a
    secure authentication mechanism and transport. Passwords used in cvs
    pserver are transmitted in plaintext and this wrapper won't change
    that. This server adds a layer of security to cvs. cvs is a very
    powerful tool and is capable of running scripts and other things.
    By running cvs in a rootjail it is possible to limit the amount of
    "damage" cvs can do if it is exploited. It is generally a good idea
    to run cvsd without any write permissions to any directory on the
    system.

%prep
    %setup -q
    %patch -p0

%build
    #   configure program
    PATH="%{l_prefix}/bin:$PATH"; export PATH
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix}

    #   build program
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT

    #   perform standard installation procedure
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/etc/init.d
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   install additional data
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/var/cvsd
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_musr@;%{l_musr};g' \
        -e 's;@l_mgrp@;%{l_mgrp};g' \
        %{SOURCE rc.cvsd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_nusr@;%{l_nusr};g' \
        -e 's;@l_ngrp@;%{l_ngrp};g' \
        %{SOURCE cvsd.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/cvsd/cvsd.conf

    #   determine installation extend
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

