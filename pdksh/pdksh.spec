##
##  pdksh.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2001 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2001 The OpenPKG Project <http://www.openpkg.org/>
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
Name:         pdksh
Summary:      Public-Domain Korn Shell
URL:          http://www.cs.mun.ca/~michael/pdksh/
Vendor:       Eric Gisin, Charles Forsyth
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Shell
License:      ?
Version:      5.2.14
Release:      20011122.0

#   list of sources
Source0:      ftp://ftp.cs.mun.ca/pub/pdksh/pdksh-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 0.9-20011025.0
PreReq:       OpenPKG, openpkg >= 0.9-20011025.0
AutoReq:      no
AutoReqProv:  no

%description
    PDKSH is a clone of the AT&T Korn shell. At the moment, it has most
    of the Ksh88 features, not much of the Ksh93 features, and a number
    of its own features. PDKSH was initially created by Eric Gisin using
    Charles Forsyth's public domain V7 shell as a base as well as parts
    of the BRL shell. Since then a number of people have maintained and
    contributed to it.

%prep
    %setup -q 

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install prefix=$RPM_BUILD_ROOT%{l_prefix}
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* 2> /dev/null || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post 
    if [ ".$1" = .1 -a -w /etc/shells ]; then
        cp -p /etc/shells /tmp/shells
        grep -v "$RPM_INSTALL_PREFIX/bin/pdksh" </tmp/shells >/etc/shells
        echo "$RPM_INSTALL_PREFIX/bin/pdksh" >>/etc/shells 
        rm -f /tmp/shells
    fi  

%postun 
    if [ ".$1" = .0 -a -w /etc/shells ]; then
        cp -p /etc/shells /tmp/shells
        grep -v "$RPM_INSTALL_PREFIX/bin/pdksh" </tmp/shells >/etc/shells
        rm -f /tmp/shells
    fi

