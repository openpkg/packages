##
##  ocaml.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_major 3.08
%define       V_minor 3

#   package information
Name:         ocaml
Summary:      Objective Caml
URL:          http://caml.inria.fr/
Vendor:       INRIA
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Language
License:      LGPL+QPL
Version:      %{V_major}.%{V_minor}
Release:      20050323

#   list of sources
Source0:      http://caml.inria.fr/pub/distrib/ocaml-%{V_major}/ocaml-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130, gcc
AutoReq:      no
AutoReqProv:  no

%description
    Caml is a strongly-typed functional programming language from the ML
    family. OCaml (Objective Caml) and Caml Light are two open source
    implementations of Caml.

%track
    prog ocaml = {
        version   = %{version}
        url       = http://caml.inria.fr/pub/distrib/
        regex     = (ocaml-(\d+\.\d+(\.\d+)*))
        url       = http://caml.inria.fr/pub/distrib/__NEWVER__/
        regex     = ocaml-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    ./configure \
        -prefix %{l_prefix} \
        -cc "%{l_cc} %{l_cflags -O}"
    %{l_make} %{l_mflags} world
    %{l_make} %{l_mflags} bootstrap
    %{l_make} %{l_mflags} opt
    %{l_make} %{l_mflags} opt.opt

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} subst \
        -e "s;^PREFIX=%{l_prefix};PREFIX=$RPM_BUILD_ROOT%{l_prefix};" \
        config/Makefile
    %{l_shtool} subst \
        -e "s;^PREFIX=.*;PREFIX=$RPM_BUILD_ROOT%{l_prefix};" \
        -e "s;^BINDIR=%{l_prefix};BINDIR=$RPM_BUILD_ROOT%{l_prefix};" \
        -e "s;^LIBDIR=%{l_prefix};LIBDIR=$RPM_BUILD_ROOT%{l_prefix};" \
        -e "s;^MANDIR=%{l_prefix};MANDIR=$RPM_BUILD_ROOT%{l_prefix};" \
        camlp4/config/Makefile
    %{l_make} %{l_mflags} install
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/*.opt \
          $RPM_BUILD_ROOT%{l_prefix}/bin/ocamlyacc \
          $RPM_BUILD_ROOT%{l_prefix}/bin/ocamlrun
    ( cd $RPM_BUILD_ROOT%{l_prefix}/bin
      for opt in *.opt; do
          mv $opt `echo $opt | sed -e 's;\.opt$;;'` || exit $?
      done
    ) || exit $?
    ( cd $RPM_BUILD_ROOT%{l_prefix}/man/man3
      for man in *.3o; do
          mv $man `echo $man | sed -e 's;\.3o$;.3;'` || exit $?
      done
    ) || exit $?
    ( echo "%{l_prefix}/lib/ocaml/stublibs"
      echo "%{l_prefix}/lib/ocaml"
    ) >$RPM_BUILD_ROOT%{l_prefix}/lib/ocaml/ld.conf
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

