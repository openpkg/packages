##
##  nessus-tool.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
Name:         nessus-tool
Summary:      Nessus Security Scanner (Tool)
URL:          http://www.nessus.org/
Vendor:       Renaud Deraison
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Security
License:      GPL
Version:      2.0.8
Release:      20031003

#   list of sources
Source0:      ftp://ftp.nessus.org/pub/nessus/nessus-%{version}/src/nessus-core-%{version}.tar.gz
Source1:      ftp://ftp.nessus.org/pub/nessus/nessus-%{version}/src/nessus-plugins-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103, X11, gcc, make
PreReq:       OpenPKG, openpkg >= 20030103, X11
BuildPreReq:  nessus-libs, glib, gtk
PreReq:       nessus-libs, glib, gtk
AutoReq:      no
AutoReqProv:  no

%description
    This is the Tool package of the Nessus Security Scanner, a security
    scanner which will audit remotely a given network and determine
    whether attackers may break into it, or misuse it in some way.

%prep
    %setup0 -q -c
    %setup1 -q -T -D -a 1

%build
    #   build nessus-core part
    pushd nessus-core
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-unix-socket=%{l_prefix}/var/nessus-tool/nessus.socket \
        --disable-syslog \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --enable-gtk
    %{l_make} %{l_mflags -O}
    popd

    #   temporarily install nessus-core for nessus-plugins building
    pushd nessus-core
    nessus_core=`pwd`
    %{l_make} %{l_mflags -O} \
        install DESTDIR=${nessus_core}/tmp
    popd

    #   build nessus-plugins part
    pushd nessus-plugins
    CC="%{l_cc}" \
    CFLAGS="-I${nessus_core}/tmp%{l_prefix}/include/nessus %{l_cflags -O}" \
    CPPFLAGS="-I${nessus_core}/tmp%{l_prefix}/include/nessus %{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-install="`%{l_shtool} echo -e %u`" \
        --enable-shared
    %{l_shtool} subst \
        -e 's;getinterfaces;local_getinterfaces;g' \
        -e 's;routethrough;local_routethrough;g' \
        -e 's;ipaddr2devname;local_ipaddr2devname;g' \
        -e 's;islocalhost;local_islocalhost;g' \
        -e 's;get_random_bytes;local_get_random_bytes;g' \
        -e 's;getsourceip;local_getsourceip;g' \
        plugins/nmap_osfingerprint/*.[ch]
    %{l_make} %{l_mflags -O}
    popd

%install
    rm -rf $RPM_BUILD_ROOT

    #   install nessus-core part
    pushd nessus-core
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    popd

    #   install nessus-plugins part
    pushd nessus-plugins
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    popd

    #   strip down installation
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

