##
##  nessus-libs.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         nessus-libs
Summary:      Nessus Security Scanner (Libraries)
URL:          http://www.nessus.org/
Vendor:       Renaud Deraison
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Monitoring
License:      GPL
Version:      2.2.9
Release:      20100110

#   list of sources
Source0:      ftp://ftp.nessus.org/pub/nessus/nessus-%{version}/src/nessus-libraries-%{version}.tar.gz
Source1:      ftp://ftp.nessus.org/pub/nessus/nessus-%{version}/src/libnasl-%{version}.tar.gz
Patch0:       nessus-libs.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, libpcap, openssl, gcc, bison, make
PreReq:       OpenPKG, openpkg >= 20040130, libpcap, openssl
AutoReq:      no
AutoReqProv:  no

%description
    This is the Library package of the Nessus Security Scanner, a
    security scanner which will audit remotely a given network and
    determine whether attackers may break into it, or misuse it in some
    way.

%track
    prog nessus-libs:libnasl = {
        disabled
        comment   = "rse: Nessus is now a commercial tool"
        version   = %{version}
        url       = ftp://ftp.nessus.org/pub/nessus/
        regex     = (nessus-\d+\.\d+\.\d+[a-z]?)
        url       = ftp://ftp.nessus.org/pub/nessus/__NEWVER__/src/
        regex     = libnasl-(__VER__)\.tar\.gz
    }
    prog nessus-libs:nessus-libraries = {
        disabled
        comment   = "rse: Nessus is now a commercial tool"
        version   = %{version}
        url       = ftp://ftp.nessus.org/pub/nessus/
        regex     = (nessus-\d+\.\d+\.\d+[a-z]?)
        url       = ftp://ftp.nessus.org/pub/nessus/__NEWVER__/src/
        regex     = nessus-libraries-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %patch -p0

%build
    tmproot=`pwd`/tmp

    #   build nessus-libraries part
    ( cd nessus-libraries
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}"
      CPPFLAGS="%{l_cppflags}"
      LDFLAGS="%{l_ldflags}"
      ./configure \
          --prefix=%{l_prefix} \
          --with-ssl=%{l_prefix} \
          --disable-nessuspcap \
          --enable-bpf-sharing \
          --disable-cipher \
          --disable-shared \
          --enable-static
      %{l_make} %{l_mflags -O}
    ) || exit $?

    #   temporarily install nessus-libraries for libnasl building
    ( cd nessus-libraries
      %{l_make} %{l_mflags -O} \
          install DESTDIR=$tmproot
      %{l_shtool} subst \
          -e "s;^\\(PREFIX=\\)\\(.*\\);\\1$tmproot\\2;" \
          $tmproot%{l_prefix}/bin/nessus-config
    ) || exit $?

    #   build libnasl part
    ( cd libnasl
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      NESSUSCONFIG=$tmproot%{l_prefix}/bin/nessus-config \
      ./configure \
          --prefix=%{l_prefix} \
          --disable-shared \
          --enable-static
      %{l_make} %{l_mflags}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT

    #   install nessus-libraries
    ( cd nessus-libraries
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?

    #   install libnasl
    ( cd libnasl
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?

    #   strip down installation
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/sbin/uninstall-nessus
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/nessus/includes.h
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

