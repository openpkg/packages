##
##  minizinc.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2018 OpenPKG Project <http://openpkg.org/>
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
Name:         minizinc
Summary:      G12 MiniZinc Constraint Solving
URL:          http://www.minizinc.org/
Vendor:       Optimisation Research Group NICTA
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      BSD
Version:      2.1.7
Release:      20180121

#   list of sources
Source0:      https://github.com/MiniZinc/libminizinc/archive/%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20160101, gecode

%description
     MiniZinc is a medium-level constraint modelling language. It is
     high-level enough to express most constraint problems easily, but
     low-level enough that it can be mapped onto existing solvers easily
     and consistently. It is a subset of the higher-level language
     Zinc. We hope it will be adopted as a standard by the Constraint
     Programming community. FlatZinc is a low-level solver input
     language that is the target language for MiniZinc. It is designed
     to be easy to translate into the form required by a solver like
     Gecode.

%track
    prog minizinc = {
        version   = %{version}
        url       = https://github.com/MiniZinc/libminizinc/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -n libminizinc-%{version}

%build
    mkdir build
    cd build
    cmake \
        -DCMAKE_BUILD_TYPE="Release" \
        -DCMAKE_INSTALL_PREFIX="%{l_prefix}" \
        -DCMAKE_C_COMPILER="%{l_cc}" \
        -DCMAKE_C_FLAGS="%{l_cflags} %{l_cppflags}" \
        -DCMAKE_EXE_LINKER_FLAGS="%{l_ldflags}" \
        -DCMAKE_CXX_COMPILER="%{l_cxx}" \
        -DCMAKE_CXX_FLAGS="%{l_cxxflags} %{l_cppflags}" \
        -DCMAKE_VERBOSE_MAKEFILE=ON \
        ..
    %{l_make} %{l_mflags -O}

%install
    (   cd build
        %{l_make} %{l_mflags} install DESTDIR="$RPM_BUILD_ROOT"
    ) || exit $?
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/mzn2fzn_test
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/doc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/cached
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/examples
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/minizinc
    for prog in mzn-fzn mzn2fzn mzn2doc solns2out; do
        mv  $RPM_BUILD_ROOT%{l_prefix}/bin/$prog \
            $RPM_BUILD_ROOT%{l_prefix}/libexec/minizinc/$prog
        ( echo "#!/bin/sh"
          echo "MZN_STDLIB_DIR=\"%{l_prefix}/share/minizinc\""
          echo "export MZN_STDLIB_DIR"
          echo "exec \"%{l_prefix}/libexec/minizinc/$prog\" \"\${1+\$@}\""
        ) >$prog
        %{l_shtool} install -c -m 755 \
            $prog $RPM_BUILD_ROOT%{l_prefix}/bin/
    done
    ( echo "#!/bin/sh"
      echo "FLATZINC_CMD=\"%{l_prefix}/bin/flatzinc\""
      echo "export FLATZINC_CMD"
      echo "exec \"%{l_prefix}/bin/mzn-fzn\" \"\${1+\$@}\""
    ) >minizinc
    %{l_shtool} install -c -m 755 \
        minizinc $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

