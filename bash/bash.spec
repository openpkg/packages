##
##  bash.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2001 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2001 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         bash
Summary:      Bourne-Again Shell
URL:          http://www.gnu.org/software/bash/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Shell
License:      GPL
Version:      2.05
Release:      %{l_branch}.0

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/bash/bash-%{version}.tar.gz
Source1:      profile
Patch0:       bash-%{version}.patch.1
Patch1:       bash-%{version}.patch.2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 0.9-20011025.0
PreReq:       OpenPKG, openpkg >= 0.9-20011025.0
AutoReq:      no
AutoReqProv:  no

%description
    Bash (Bourne-Again Shell) is an sh-compatible command language interpreter
    that executes commands read from the standard input or from a file. Bash
    also incorporates useful features from the Korn and C shells (ksh and csh).
    Bash is intended to be a conformant implementation of the IEEE POSIX Shell
    and Tools specification (IEEE Working Group 1003.2).

%prep
    %setup -q 
    %patch0 -p0
    %patch1 -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_rpmtool} subst \
        's;^\(#define.*SYS_PROFILE["^]*\).*;\1 "%{l_prefix}/etc/bash/profile";' \
        -- pathnames.h
    %{l_rpmtool} subst \
        's;/etc/profile;%{l_prefix}/etc/bash/profile;' \
        -- doc/bash.1
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install prefix=$RPM_BUILD_ROOT%{l_prefix}
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/bashbug.1
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/bashbug
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/bash
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/bash
    %{l_shtool} install -c -m 644 -e "s;@l_prefix@;%{l_prefix};g" \
        %{SOURCE profile} $RPM_BUILD_ROOT%{l_prefix}/etc/bash/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/bash/profile'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post 
    if [ ".$1" = .1 -a -w /etc/shells ]; then
        cp -p /etc/shells /tmp/shells
        grep -v "$RPM_INSTALL_PREFIX/bin/bash" </tmp/shells >/etc/shells
        echo "$RPM_INSTALL_PREFIX/bin/bash" >>/etc/shells 
        rm -f /tmp/shells
    fi  

%postun 
    if [ ".$1" = .0 -a -w /etc/shells ]; then
        cp -p /etc/shells /tmp/shells
        grep -v "$RPM_INSTALL_PREFIX/bin/bash" </tmp/shells >/etc/shells
        rm -f /tmp/shells
    fi

