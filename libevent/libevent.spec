##
##  libevent.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2008 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_openpkg      1.4.3
%define       V_libevent     1.4.3-stable
%define       V_libeventxx   1.0

#   package information
Name:         libevent
Summary:      Asynchronous Event Notification Library
URL:          http://monkey.org/~provos/libevent/
Vendor:       Niels Provos
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Network
License:      BSD
Version:      %{V_openpkg}
Release:      20080419

#   list of sources
Source0:      http://monkey.org/~provos/libevent-%{V_libevent}.tar.gz
Source1:      http://www.llucax.com.ar/~luca/eventxx/releases/eventxx-%{V_libeventxx}.tar.gz
Patch0:       libevent.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    The libevent API provides a mechanism to execute a callback function
    when a specific event occurs on a file descriptor or after a timeout
    has been reached.

%track
    prog libevent = {
        version   = %{V_libevent}
        url       = http://monkey.org/~provos/libevent/
        regex     = libevent-(\d+(\.\d+)+[a-z]?)\.tar\.gz
    }
    prog libevent:libeventxx = {
        version   = %{V_libeventxx}
        url       = http://www.llucax.com.ar/~luca/eventxx/releases/
        regex     = eventxx-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n libevent-%{V_libevent}
    %setup -q -n libevent-%{V_libevent} -T -D -a 1
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;\(ACLOCAL\)=.*;\1=true;' \
        -e 's;\(AUTOCONF\)=.*;\1=true;' \
        -e 's;\(AUTOMAKE\)=.*;\1=true;' \
        -e 's;\(AUTOHEADER\)=.*;\1=true;' \
        -e 's;\(MAKEINFO\)=.*;\1=true;' \
        -e 's;\(AMTAR\)=.*;\1=true;' \
        configure
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags} -g" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --disable-shared
    %{l_make} %{l_mflags -O} SUBDIRS=.

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -p $RPM_BUILD_ROOT%{l_prefix}/man/man3
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT SUBDIRS=.
    %{l_shtool} install -c -m 644 eventxx-*/eventxx $RPM_BUILD_ROOT%{l_prefix}/include/
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/event_rpcgen.py
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

