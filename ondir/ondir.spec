##
##  ondir.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         ondir
Summary:      Execute Commands On Directory Change
URL:          http://swapoff.org/OnDir
Vendor:       Alec Thomas
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Terminal
License:      GPL
Version:      0.2.2
Release:      20040207

#   package options
%option       with_localrc  no

#   list of sources
Source0:      http://swapoff.org/files/ondir/ondir-%{version}.tar.gz
Source1:      ondir.conf

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    OnDir executes shell run-commands on enter and on leave of
    particular directories.

%track
    prog ondir = {
        version   = %{version}
        url       = http://swapoff.org/OnDir
        regex     = ondir-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    cflags="%{l_cflags -O}"
    cflags="$cflags -DVERSION=\\\"\$(VERSION)\\\""
    cflags="$cflags -DGLOBAL_CONF=\\\"%{l_prefix}/etc/ondir/ondir.conf\\\""
%if "%{with_localrc}" == "yes"
    cflags="$cflags -DUSE_ONENTERLEAVE"
%endif
    %{l_make} %{l_mflags -O} \
        CC="%{l_cc}" CFLAGS="$cflags"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ondir \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        ondir $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        ondir.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE ondir.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/ondir/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

