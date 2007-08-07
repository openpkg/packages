##
##  libssh2.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_libssh2    0.17
%define       V_libssh     0.2
%define       V_net_ssh2   0.10

#   package information
Name:         libssh2
Summary:      SSH2 Protocol Client Library
URL:          http://www.libssh2.org/
Vendor:       Sara Golemon
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        SSH
License:      BSD-style
Version:      %{V_libssh2}
Release:      20070807

#   package options
%option       with_perl  no

#   list of sources
Source0:      http://switch.dl.sourceforge.net/sourceforge/libssh2/libssh2-%{V_libssh2}.tar.gz
Source1:      http://0xbadc0de.be/libssh/libssh-%{V_libssh}.tgz
Source2:      http://www.cpan.org/authors/id/D/DB/DBROBINS/Net-SSH2-%{V_net_ssh2}.tar.gz
Patch0:       libssh2.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  openssl, zlib
PreReq:       openssl, zlib
%if "%{with_perl}" == "yes"
BuildPreReq:  perl, perl-openpkg
PreReq:       perl
%endif
AutoReq:      no
AutoReqProv:  no

%description
    This package contains both libssh2, a C library implementing the
    SSH2 protocol, and libssh, an independent C library implementing the
    SSH1 and SSH2 protocols. Additionally, Net::SSH2, the Perl bindings
    to libssh2, is optionally provided, too.

%track
    prog libssh2 = {
        version   = %{V_libssh2}
        url       = http://prdownloads.sourceforge.net/libssh2/
        regex     = libssh2-(__VER__)\.tar\.gz
    }
    prog libssh2:libssh = {
        version   = %{V_libssh}
        url       = http://0xbadc0de.be/wiki/libssh:libssh
        regex     = libssh-(__VER__)\.tgz
    }
    prog libssh2:perl = {
        version   = %{V_net_ssh2}
        url       = http://www.cpan.org/authors/id/D/DB/DBROBINS/
        regex     = Net-SSH2-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %patch -p0

%build
    ( cd libssh2-%{V_libssh2}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --mandir=%{l_prefix}/man \
          --with-openssl=%{l_prefix} \
          --with-libz=%{l_prefix} \
          --disable-shared
      %{l_make} %{l_mflags -O}
    ) || exit $?
    ( cd libssh-%{V_libssh}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --disable-shared
      %{l_make} %{l_mflags}
    ) || exit $?
%if "%{with_perl}" == "yes"
    %{l_shtool} subst \
        -e 's:inc = \(.\).*\(.;\):inc = \1../libssh2-%{V_libssh2}/include\2:' \
        -e 's:lib = \(.\).*\(.;\):lib = \1../libssh2-%{V_libssh2}/src\2:' \
        Net-SSH2-%{V_net_ssh2}/Makefile.PL
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d Net-SSH2-%{V_net_ssh2} configure build
%endif

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd libssh2-%{V_libssh2}
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?
    ( cd libssh-%{V_libssh}
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?
%if "%{with_perl}" == "yes"
    %{l_prefix}/bin/perl-openpkg -d Net-SSH2-%{V_net_ssh2} install
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
%else
    >perl-openpkg-files
%endif
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

