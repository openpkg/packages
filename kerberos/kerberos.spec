##
##  kerberos.spec -- OpenPKG RPM Specification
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
Name:         kerberos
Summary:      Kerberos Network Authentication System
URL:          http://web.mit.edu/kerberos/www/
Vendor:       MIT
Packager:     The OpenPKG Project
Distribution: OpenPKG [PLUS]
Group:        Cryptography
License:      MIT
Version:      1.2.8
Release:      20030708

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      http://www.mirrors.wiretapped.net/security/cryptography/apps/kerberos/krb5-mit/unix/krb5-%{version}.tar.gz
Source1:      rc.kerberos
Source2:      fsl.kerberos
Patch0:       kerberos.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030415, flex, bison, make
PreReq:       OpenPKG, openpkg >= 20030415
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl
PreReq:       fsl
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Kerberos is a network authentication protocol. It is designed to
    provide strong authentication for client/server applications by
    using secret-key cryptography. This is the free implementation of
    this protocol, as available from the Massachusetts Institute of
    Technology (MIT). Kerberos is available in many commercial products
    as well.

%prep
    %setup -q -n krb5-%{version}
    %patch -p1

%build
    cd src
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    LDFLAGS="%{l_fsl_ldflags}" \
    LIBS="%{l_fsl_libs}" \
    ./configure \
        --prefix=%{l_prefix} \
        --libexecdir=%{l_prefix}/libexec/kerberos \
        --without-krb4 \
        --disable-shared
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/kerberos
    ( cd src
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit 1

    #   polish installation
    %{l_shtool} mkdir -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/kerberos \
        $RPM_BUILD_ROOT%{l_prefix}/lib/kerberos \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/kerberos

    #   include catalog compiler for libcomm
    ( cd src/util/et
      %{l_shtool} install -c -m 755 \
        compile_et $RPM_BUILD_ROOT%{l_prefix}/libexec/
      %{l_shtool} install -c -m 644 \
        compile_et.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    ) || exit 1

    for i in telnet ftp rcp rlogin rsh uuclient ; do
        mv \
            $RPM_BUILD_ROOT%{l_prefix}/bin/$i \
            $RPM_BUILD_ROOT%{l_prefix}/bin/k$i
        if test -f $RPM_BUILD_ROOT%{l_prefix}/man/man8/$i.1 ; then
            mv \
                $RPM_BUILD_ROOT%{l_prefix}/man/man1/$i.1 \
                $RPM_BUILD_ROOT%{l_prefix}/man/man1/k$i.1
        fi
    done

    for i in ftpd telnetd uuserver ; do
        mv \
            $RPM_BUILD_ROOT%{l_prefix}/sbin/$i \
            $RPM_BUILD_ROOT%{l_prefix}/libexec/k$i
        if test -f $RPM_BUILD_ROOT%{l_prefix}/man/man8/$i.8 ; then
            mv \
                $RPM_BUILD_ROOT%{l_prefix}/man/man8/$i.8 \
                $RPM_BUILD_ROOT%{l_prefix}/man/man8/k$i.8
        fi
    done

    mv \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/* \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/
    rmdir $RPM_BUILD_ROOT%{l_prefix}/sbin

    rmdir $RPM_BUILD_ROOT%{l_prefix}/include/asn.1
    mv \
        $RPM_BUILD_ROOT%{l_prefix}/include/*.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/gssapi \
        $RPM_BUILD_ROOT%{l_prefix}/include/kerberosIV \
        $RPM_BUILD_ROOT%{l_prefix}/include/kerberos/
    mv \
        $RPM_BUILD_ROOT%{l_prefix}/lib/*.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/kerberos/

    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gnats
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_susr@;%{l_susr};g' \
        -e 's;@l_rusr@;%{l_rusr};g' \
        -e 's;@l_rgrp@;%{l_rgrp};g' \
        %{SOURCE rc.kerberos} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE fsl.kerberos} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.kerberos'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

