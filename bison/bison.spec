##
##  bison.spec -- OpenPKG RPM Specification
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

#   package versions
%define       V_new      1.875e
%define       V_old      1.35

#   package information
Name:         bison
Summary:      Yacc-compatible LALR(1) Parser Generator
URL:          http://www.gnu.org/software/bison/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        CORE
Group:        Language
License:      GPL
Version:      %{V_new}
Release:      20041221

#   list of sources
Source0:      ftp://alpha.gnu.org/gnu/bison/bison-%{V_new}.tar.gz
Source1:      ftp://ftp.gnu.org/gnu/bison/bison-%{V_old}.tar.gz
Patch0:       bison.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040212, m4, make
PreReq:       OpenPKG, openpkg >= 20040212, m4
AutoReq:      no
AutoReqProv:  no

%description
    Bison is a general-purpose parser generator that converts a grammar
    description for an LALR(1) context-free grammar into a C program
    to parse that grammar. Once you are proficient with bison, you may
    use it to develop a wide range of language parsers, from those used
    in simple desk calculators to complex programming languages. Bison
    is upward compatible with yacc: all properly-written yacc grammars
    ought to work with bison with no change. Anyone familiar with yacc
    should be able to use bison with little trouble.

%track
    prog bison:new = {
        version   = %{V_new}
        url       = ftp://alpha.gnu.org/gnu/bison/
        regex     = bison-(1\.[5-9]\d+[a-z])\.tar\.gz
    }
    prog bison:old = {
        version   = %{V_old}
        url       = ftp://ftp.gnu.org/gnu/bison/
        regex     = bison-(1\.3\d+)\.tar\.gz
    }

%prep
    %setup -q -c -n bison-%{V_new}
    %patch -p0 -d bison-%{V_new}
    %setup -q -T -D -a 1
    %{l_shtool} subst \
        -e 's;\(.*\)getopt$U.$(OBJEXT) *\(.*\);\1\2;' \
        -e 's;\(.*\)getopt1$U.$(OBJEXT) *\(.*\);\1\2;' \
        bison-%{V_old}/lib/Makefile.in

%build
    ( cd bison-%{V_new}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CONFIG_SHELL=/bin/sh \
      ./configure \
          --prefix=%{l_prefix} \
          --disable-nls
      %{l_make} -f Makefile %{l_mflags}
    ) || exit $?
    ( cd bison-%{V_old}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CONFIG_SHELL=/bin/sh \
      ./configure \
          --prefix=%{l_prefix}
          --disable-nls
      %{l_make} -f Makefile %{l_mflags}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd bison-%{V_old}
      %{l_make} -f Makefile %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
      mv $RPM_BUILD_ROOT%{l_prefix}/bin/bison \
         $RPM_BUILD_ROOT%{l_prefix}/bin/bison-old
      mv $RPM_BUILD_ROOT%{l_prefix}/man/man1/bison.1 \
         $RPM_BUILD_ROOT%{l_prefix}/man/man1/bison-old.1
    ) || exit $?
    ( cd bison-%{V_new}
      %{l_make} -f Makefile %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/charset.alias
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

