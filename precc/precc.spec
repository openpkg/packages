##
##  precc.spec -- OpenPKG RPM Package Specification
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
Name:         precc
Summary:      Infinite-Lookahead Compiler-Compiler for Context-Dependent Grammars
URL:          http://www.afm.sbu.ac.uk/precc/
Vendor:       P. Breuer & J. Bowen
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        CompilerCompiler
License:      Open Source
Version:      2.60
Release:      20071004

#   list of sources
Source0:      ftp://oboe.it.uc3m.es/pub/Programs/precc-%{version}.tgz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, bash, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    PRECC eXtended is an infinite-lookahead compiler-compiler for
    context dependent grammars developed during and after the ESPRIT II
    REDO project. The generated code is ANSI C. Specification scripts
    are in very extended BNF with inherited and synthetic attributes
    allowed. Scripts can be compiled in separate modules, and linked
    together later. Meta-production rules are allowed. The technology is
    essentially LL(oo) with optimizations. A converter for yacc scripts
    is available, too.

%track
    prog precc = {
        version   = %{version}
        url       = ftp://oboe.it.uc3m.es/pub/Programs/
        regex     = precc-(__VER__)\.tgz
    }

%prep
    %setup -q

%build
    ( cd build
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      %{l_prefix}/bin/bash ../src/configure \
          --prefix=$RPM_BUILD_ROOT%{l_prefix} \
          --srcdir=$PWD/../src/
      %{l_make} %{l_mflags} \
          BLDDIR="$PWD" \
          all
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT

    ( cd build
      %{l_make} %{l_mflags} \
          BLDDIR="$PWD" \
          INSTALL_ROOT="$RPM_BUILD_ROOT" \
          prefix="%{l_prefix}" \
          install install-doc
    ) || exit $?

    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/precc \
        $RPM_BUILD_ROOT%{l_prefix}/share/precc
    mv  $RPM_BUILD_ROOT%{l_prefix}/include/*.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/precc/
    mv  $RPM_BUILD_ROOT%{l_prefix}/share/doc/preccx \
        $RPM_BUILD_ROOT%{l_prefix}/share/precc/doc
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/libcc1.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/libprecc1.a
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/libcc2.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/libprecc2.a
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/libcc4.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/libprecc4.a

    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    strip  $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%doc %{l_prefix}/share/precc/doc/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

