##
##  apt.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_apt_base 0.5.15
%define       V_apt_rev  3
%define       V_apt4rpm  0.65.3

#   package information
Name:         apt
Summary:      Advanced Packaging Tool
URL:          https://moin.conectiva.com.br/AptRpm
Vendor:       Jason Gunthorpe et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Bootstrapping
License:      GPL
Version:      %{V_apt_base}.%{V_apt_rev}
Release:      20031128

#   list of sources
Source0:      http://moin.conectiva.com.br/files/AptRpm/attachments/apt-%{V_apt_base}cnc%{V_apt_rev}.tar.bz2
Source1:      http://osdn.dl.sourceforge.net/sourceforge/apt4rpm/apt4rpm-%{V_apt4rpm}.tar.bz2
Source2:      apt.conf
Source3:      rpmpriorities
Patch0:       apt.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030913, ncurses, readline, make, gcc, autoconf
PreReq:       OpenPKG, openpkg >= 20030913, ncurses, readline
AutoReq:      no
AutoReqProv:  no

%description
    This is Connectiva's port of the Debian's Advanced Packaging Tool
    (APT), running on top of the OpenPKG RPM packaging infrastructure.
    APT is an advanced package management utility front-end which allows
    you to easily perform package installation, upgrading and removal.
    Dependencies are automatically handled.

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    cd apt-%{V_apt_base}cnc%{V_apt_rev}
    %patch -p0 -P 0

    #   replace hard-coded paths with OpenPKG ones
    l_rpmlibs=""
    case "%{l_platform -t}" in
        *sunos* ) l_rpmlibs="${l_rpmlibs} -lsocket" ;;
    esac
    find . -type f ! -name "*.orig" -print | \
    xargs %{l_shtool} subst \
        %{l_value -s l_prefix} \
        -e 's;@l_bindir@;%{l_prefix}/bin;g' \
        -e 's;@name@;apt;g' \
        -e "s;@rpmlibs@;`%{l_prefix}/bin/rpm-config --libs`;g" \
        -e "s;@l_rpmlibs@;${l_rpmlibs};g"

    #   regenerate GNU autoconf based files
    %{l_prefix}/bin/autoconf

%build
    #   configure and build Apt base package
    ( cd apt-%{V_apt_base}cnc%{V_apt_rev}
      #   configure package
      defines="-DOLD_FLATSCHEME"
      case "%{l_platform -t}" in
          *sunos* ) defines="$defines -DOPENPKG_SOLARIS" ;;
      esac
      CC="%{l_cc}" \
      CPPFLAGS="%{l_cppflags} `%{l_prefix}/bin/rpm-config --cppflags` $defines" \
      CFLAGS="%{l_cflags} `%{l_prefix}/bin/rpm-config --cflags`" \
      LDFLAGS="%{l_ldflags} `%{l_prefix}/bin/rpm-config --ldflags`" \
      ./configure \
          --prefix=%{l_prefix} \
          --libdir=%{l_prefix}/lib/apt \
          --localstatedir=%{l_prefix}/var/apt \
          --disable-shared \
          --enable-static \
          --disable-nls \
          --disable-docs

      #   disable localization stuff
      %{l_shtool} subst \
          -e 's;^POFILES =.*$;POFILES =;g' \
          -e 's;^GMOFILES =.*$;GMOFILES =;g' \
          -e 's;^DUMMYPOFILES =.*$;DUMMYPOFILES =;g' \
          -e 's;^CATALOGS =.*$;CATALOGS =;g' \
          po/Makefile

      #   build package
      %{l_make} %{l_mflags}
    ) || exit $?

    #   configure and build Apt4RPM add-on package
    ( cd apt4rpm-%{V_apt4rpm}
      %{l_shtool} subst \
          -e 's;/${PACKAGE};;' \
          configure
      PATH="@l_prefix@/lib/openpkg:$PATH"
      ./configure \
          --prefix=%{l_prefix} \
          --libdir=%{l_prefix}/lib/apt \
          --enable-docs=no
      %{l_make} %{l_mflags}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT

    #   install Apt base package
    ( cd apt-%{V_apt_base}cnc%{V_apt_rev}
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?

    #   install Apt4RPM add-on package
    ( cd apt4rpm-%{V_apt4rpm}
      %{l_shtool} subst \
          -e 's;$(MAKE) $(AM_MAKEFLAGS) install-data-hook;true;' \
          Makefile
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?

    #   remove unnecessary files
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/apt4rpm

    #   remove file that conflicts with 'grep' package
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/charset.alias

    #   create directory for local state
    for dir in lib/lists lib/lists/partial cache/archives/partial; do
        %{l_shtool} mkdir -f -p -m 755 \
            $RPM_BUILD_ROOT%{l_prefix}/var/apt/$dir
    done

    #   install default (blank) configuration files
    %{l_shtool} mkdir -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apt
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE apt.conf} %{SOURCE rpmpriorities} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apt/

    #   strip down installation
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/*             >/dev/null 2>&1 || true
    strip $RPM_BUILD_ROOT%{l_prefix}/lib/apt/methods/* >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/apt/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

