##
##  autoconf.spec -- OpenPKG RPM Specification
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

#   version numbers
%define       V_latest 2.59
%define       V_old    2.13

#   package information
Name:         autoconf
Summary:      GNU Source Autoconfiguration
URL:          http://www.gnu.org/software/autoconf/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        CORE
Group:        Development
License:      GPL
Version:      %{V_latest}
Release:      20040429

#   list of sources
Source1:      ftp://ftp.gnu.org/gnu/autoconf/autoconf-%{V_latest}.tar.gz
Source0:      ftp://ftp.gnu.org/gnu/autoconf/autoconf-%{V_old}.tar.gz
Patch0:       autoconf.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, m4 >= 1.4, perl, make
PreReq:       OpenPKG, openpkg >= 20040130, m4 >= 1.4, perl
AutoReq:      no
AutoReqProv:  no

%description
    Autoconf is an extensible package of m4 macros that produce shell
    scripts to automatically configure software source code packages.
    These scripts can adapt the packages to many kinds of UNIX-like
    systems without manual user intervention. Autoconf creates a
    configuration script for a package from a template file that lists
    the operating system features that the package can use, in the form
    of m4 macro calls.

%track
    prog autoconf = {
        version   = %{version}
        url       = ftp://ftp.gnu.org/gnu/autoconf/
        regex     = autoconf-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c -n autoconf-%{V_latest}
    %setup -q -T -D -a 1
    %patch -p0

%build
    #   configure and build Autoconf (deprecated version)
    ( cd autoconf-%{V_old}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ./configure \
          --prefix=%{l_prefix} \
          --program-suffix=-old
      %{l_shtool} subst \
          -e 's;\(acdatadir = $(datadir)/autoconf\);\1/old;' \
          Makefile
      %{l_make} %{l_mflags}
    ) || exit $?

    #   configure and build Autoconf (current version)
    ( cd autoconf-%{V_latest}
      %{l_shtool} subst \
          -e 's;^\(PACKAGE_STRING=.GNU Autoconf [0-9.]*\)\(.\);\1 (%{l_openpkg_release})\2;g' \
          configure
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ACLOCAL=true \
      AUTOMAKE=true \
      AUTOCONF=true \
      AUTOHEADER=true \
      MAKEINFO=true \
      ./configure \
          --prefix=%{l_prefix}
      %{l_make} %{l_mflags}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT

    #   configure and build Autoconf (deprecated version)
    ( cd autoconf-%{V_old}
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix}
      mv $RPM_BUILD_ROOT%{l_prefix}/info/autoconf.info \
         $RPM_BUILD_ROOT%{l_prefix}/info/autoconf-old.info
    ) || exit $?

    #   configure and build Autoconf (current version)
    ( cd autoconf-%{V_latest}
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix}
    ) || exit $?

    #   strip down installation
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/xemacs
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

