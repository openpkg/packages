##
##  dsh.spec -- OpenPKG RPM Specification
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
Name:         dsh
Summary:      Dancer's Distributed shell
URL:          http://www.netfort.gr.jp/~dancer/software/dsh.html
Vendor:       Junichi Uekawa
Packager:     The OpenPKG Project
Distribution: OpenPKG [JUNK]
Group:        Shell
License:      GPL
Version:      0.0.17
Release:      20020810

#   list of sources
Source0:      http://www.netfort.gr.jp/~dancer/software/downloads/dsh_%{version}.tar.gz
Source1:      dsh.conf
Source2:      machines.list
Source3:      localhost

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020221
PreReq:       OpenPKG, openpkg >= 20020221, openssh
AutoReq:      no
AutoReqProv:  no
ExclusiveOS:  linux2.2

%description
    Dsh executes command remotely on several different machines at the same
    time.

    Options: none

%prep
    %setup -q -n dsh

%build
    %{l_shtool} subst \
        -e 's;^\(#define DSH_CONF\).*$;\1 "%{l_prefix}/etc/dsh/dsh.conf";' \
        -- dsh.h
    %{l_shtool} subst \
        -e 's;/etc\(/dsh/dsh.conf\);%{l_prefix}/etc\1;' \
        -e 's;/etc\(/dsh/machines.list\);%{l_prefix}/etc\1;' \
        -e 's;/etc\(/dsh/group\);%{l_prefix}/etc\1;' \
        -- dsh.1 parameter.c
    %{l_shtool} subst \
        -e 's;^	gcc ;	$(CC) $(CFLAGS) ;' \
        -- Makefile
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/dsh/group \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -m 755 dsh $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 dsh.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE dsh.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/dsh/
    %{l_shtool} install -c -m 644 \
        %{SOURCE machines.list} $RPM_BUILD_ROOT%{l_prefix}/etc/dsh/
    %{l_shtool} install -c -m 644 \
        %{SOURCE localhost} $RPM_BUILD_ROOT%{l_prefix}/etc/dsh/group/
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%config %{l_prefix}/etc/dsh/dsh.conf' \
        '%config %{l_prefix}/etc/dsh/machines.list' \
        '%config %{l_prefix}/etc/dsh/group/localhost' \

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

