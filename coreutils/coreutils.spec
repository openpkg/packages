##
##  coreutils.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_alpha   5.1.3
%define       V_release 5.2.0

#   package information
Name:         coreutils
Summary:      GNU Core Utilities
URL:          http://www.gnu.org/software/coreutils/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Utility
License:      GPL
Version:      %{V_release}
Release:      20040220

#   package options
%option       with_legacy  no

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/coreutils/coreutils-%{version}.tar.bz2
Patch0:       coreutils.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, perl
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    The GNU Core Utilities are the basic file, shell and text
    manipulation utilities of the GNU operating system. These are the
    core utilities which are expected to exist on every operating
    system. Previously these utilities were offered as three individual
    sets of GNU utilities, fileutils, shellutils, and textutils. Those
    three have been combined into a single set of utilities call the
    coreutils.

    The provided GNU utilities are: basename, chroot, date, dirname,
    echo, env, expr, factor, false, groups, hostid, hostname, id
    logname, nice, nohup, pathchk, pinky, printenv, printf, pwd, seq,
    sleep, stty, tee, test, true, tty, uname, users, who, whoami, yes,
    chgrp, chmod, chown, cp, dd, df, dir, dircolors, du, install, ln,
    ls, mkdir, mkfifo, mknod, mv, rm, rmdir, shred, sync, touch, vdir.

%track
    prog coreutils:alpha = {
        version   = %{V_alpha}
        url       = ftp://alpha.gnu.org/gnu/coreutils/
        regex     = coreutils-(__VER__)\.tar\.(gz|bz2)
    }
    prog coreutils:release = {
        version   = %{V_release}
        url       = ftp://ftp.gnu.org/gnu/coreutils/
        regex     = coreutils-(__VER__)\.tar\.(gz|bz2)
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;^\(install-exec-local:\).*;\1;' \
        -e 's;^\(bin_PROGRAMS =\);\1 su;' \
        src/Makefile.in
    ( cd man && touch nice.1 stat.1 test.1 ls.1 dir.1 vdir.1 ) || exit 1

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    CONFIG_SHELL="%{l_bash}" \
    HELP2MAN="true" \
    ./configure \
        --prefix=%{l_prefix} \
        --program-prefix=g \
        --disable-nls
    chmod a+rx config/install-sh
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f "$RPM_BUILD_ROOT%{l_prefix}/bin/g["
    #   rename gpr utility to avoid conflict with graphviz
    #   legacyname becomes nupr
    mv "$RPM_BUILD_ROOT%{l_prefix}/bin/gpr" \
       "$RPM_BUILD_ROOT%{l_prefix}/bin/gnupr" 2>/dev/null || true
    mv "$RPM_BUILD_ROOT%{l_prefix}/man/man1/gpr.1" \
       "$RPM_BUILD_ROOT%{l_prefix}/man/man1/gnupr.1" 2>/dev/null || true
%if "%{with_legacy}" == "yes"
    ( cd $RPM_BUILD_ROOT%{l_prefix}/bin
      for i in g*; do
          ln -s $i `echo "$i" | sed -e 's;^g;;'`
      done
      cd $RPM_BUILD_ROOT%{l_prefix}/man/man1
      for i in g*; do
          ln -s $i `echo "$i" | sed -e 's;^g;;'`
      done
    ) || exit $?
%endif
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/charset.alias
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%attr(4711,%{l_susr},%{l_mgrp}) %{l_prefix}/bin/gsu'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

