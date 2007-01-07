##
##  sudosh.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         sudosh
Summary:      SUDO Shell
URL:          http://sudosh.sourceforge.net/
Vendor:       Douglas Richard Hanks, Jr.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        ShellUtils
License:      Open Software License
Version:      1.8.2
Release:      20070107

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      http://sudosh.sourceforge.net/sudosh-%{version}.tar.bz2
Source1:      sudosh.conf
Source2:      fsl.sudosh
Source3:      rc.sudosh
Patch0:       sudosh.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    sudosh(1) is a filter and can be used as a login shell. sudosh(1)
    takes advantage of PTY devices in order to sit between the user's
    keyboard and a program, in this case a shell. sudosh(1) was designed
    specifically to be used in conjunction with sudo(1) or by itself
    as a login shell. sudosh(1) allows the execution of a root shell
    with logging. Every command the user types within the root shell is
    logged as well as the output. The sessions later can be replayed for
    reviewing purposes.

%track
    prog sudosh = {
        version   = %{version}
        url       = http://sudosh.sourceforge.net/
        regex     = sudosh-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %patch -p0

%build
    #   configure program
    export CC="%{l_cc}"
    export CFLAGS="%{l_cflags -O}"
    export CPPFLAGS="%{l_cppflags}"
    export LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}"
    export LIBS="%{l_fsl_libs}"
    case "%{l_platform -t}" in
        *-freebsd* ) LIBS="$LIBS -lutil" ;;
    esac
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/sudosh \
        --with-logdir=%{l_prefix}/var/sudosh

    #   build program
    %{l_make} %{l_mflags -O}

%install
    #   install program
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        sysconfdir=$RPM_BUILD_ROOT%{l_prefix}/etc/sudosh

    #   strip down installation files
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE sudosh.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/sudosh/

    #   create run-time directories
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/sudosh \
        $RPM_BUILD_ROOT%{l_prefix}/var/sudosh/session

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.sudosh} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.sudosh} $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/sudosh/*' \
        '%attr(-,%{l_musr},%{l_mgrp}) %{l_prefix}/var/sudosh' \
        '%attr(1777,%{l_musr},%{l_mgrp}) %{l_prefix}/var/sudosh/session'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%preun
    [ $1 -eq 0 ] || exit 0
    rm -f $RPM_INSTALL_PREFIX/var/sudosh/session/* >/dev/null 2>&1 || true
    rm -f $RPM_INSTALL_PREFIX/var/sudosh/*.log*    >/dev/null 2>&1 || true
    exit 0

