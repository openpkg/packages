##
##  libradius.spec -- OpenPKG RPM Specification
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
Name:         libradius
Summary:      RADIUS Client Library
URL:          ftp://ftp.openpkg.org/sources/CPY/VERSIONED/libradius/
Vendor:       John Polstra
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      BSD
Version:      20040920
Release:      20040920

#   list of sources
Source0:      ftp://ftp.openpkg.org/sources/CPY/VERSIONED/libradius/libradius-%{version}.tar.gz
Source1:      radius.conf

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    The libradius library implements the client side of the Remote
    Authentication Dial-In User Service (RADIUS). RADIUS, defined in
    RFCs 2138 and 2139, allows clients to perform authentication and
    accounting by means of network requests to remote servers. This
    implementation was originally written by John Polstra, and donated
    to the FreeBSD project by Juniper Networks, Inc.

%track
    prog libradius = {
        version   = %{version}
        url       = ftp://ftp.openpkg.org/sources/CPY/VERSIONED/libradius/
        regex     = libradius-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n libradius

%build
    %{l_shtool} subst \
        -e 's;/etc/radius.conf;%{l_prefix}/etc/libradius/radius.conf;' \
        radlib_private.h
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        DESTDIR=$RPM_BUILD_ROOT PREFIX=%{l_prefix}
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/libradius
    %{l_shtool} install -c -m 644 \
        %{SOURCE radius.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/libradius/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/libradius/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

