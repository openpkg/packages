##
##  oidentd.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         oidentd
Summary:      RFC1413 Identification Daemon
URL:          http://dev.ojnk.net/
Vendor:       Ojnk Software Design
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      GPL
Version:      2.0.7
Release:      20040207

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/ojnk/oidentd-%{version}.tar.gz
Source1:      oidentd.conf
Source2:      rc.oidentd
Patch0:       oidentd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    oidentd is an Ident (RFC1413 compliant) daemon which can handle
    local and IP masqueraded/NA connections. It has a flexible mechanism
    for specifying Ident responses. Users can even be granted permission
    to specify their own ident responses. Responses can be specified
    according to host and port pairs.

%track
    prog oidentd = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/sourceforge/ojnk/
        regex     = oidentd-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    #   configure program
    %{l_shtool} subst \
        -e 's;/etc/oidentd\.conf;%{l_prefix}/etc/oidentd/oidentd.conf;' \
        -e 's;/etc/oidentd_masq\.conf;%{l_prefix}/etc/oidentd/oidentd_masq.conf;' \
        -e 's;/var/run/oidentd.pid;%{l_prefix}/var/oidentd/oidentd.pid;' \
        src/oidentd.h
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix}

    #   build program
    %{l_make} %{l_mflags -O}

%install
    #   install program
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true

    #   install additional files
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/oidentd \
        $RPM_BUILD_ROOT%{l_prefix}/var/oidentd
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.oidentd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE oidentd.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/oidentd/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/oidentd/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

