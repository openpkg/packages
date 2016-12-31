##
##  minizinc.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      BSD
Version:      1.6
Release:      20141006

#   list of sources
Source0:      http://www.minizinc.org/downloads/release-%{version}/minizinc-%{version}-i686-pc-linux-gnu.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, mercury, gcc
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
        url       = http://www.minizinc.org/downloads/
        regex     = release-(\d+\.\d+)/
    }

%prep
    %setup -q

%build
    (   cd src/fzn-parser
        %{l_make} %{l_mflags}
    ) || exit $?
    (   cd src/minizinc
        mmc --make minizinc
    ) || exit $?
    (   cd src/xml2fzn
        mmc --make xml2fzn
    ) || exit $?
    (   cd src/fzn2xcsp
        mmc -f *.m ../frontend/*.m
        mmc --make fzn2xcsp
    ) || exit $?
    (   cd src/fzn2xml
        mmc -f *.m ../frontend/*.m
        mmc --make fzn2xml
    ) || exit $?
    (   cd src/mzn2fzn
        mmc -f *.m ../frontend/*.m
        mmc --make mzn2fzn
    ) || exit $?
    (   cd src/solns2dzn
        mmc --make solns2dzn
    ) || exit $?
    (   cd src/solns2out
        mmc -f *.m ../frontend/*.m ../mzn2fzn/*.m
        mmc --make solns2out
    ) || exit $?

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/minizinc \
        $RPM_BUILD_ROOT%{l_prefix}/lib/minizinc
    %{l_shtool} install -c -s -m 755 \
        src/fzn-parser/fzp $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        src/minizinc/minizinc $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        src/xml2fzn/xml2fzn $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        src/fzn2xcsp/fzn2xcsp $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        src/fzn2xml/fzn2xml $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        src/solns2dzn/solns2dzn $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        src/solns2out/solns2out $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        src/mzn2fzn/mzn2fzn $RPM_BUILD_ROOT%{l_prefix}/libexec/minizinc/
    ( echo "#!/bin/sh"
      echo "export MZN_STDLIB_DIR=\"%{l_prefix}/lib/minizinc\""
      echo "exec \"%{l_prefix}/libexec/minizinc/mzn2fzn\" \"\${1+\$@}\""
    ) >mzn2fzn
    %{l_shtool} install -c -m 755 \
        mzn2fzn $RPM_BUILD_ROOT%{l_prefix}/bin/
    cp -rp lib/minizinc/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/minizinc/
    ( echo "#!/bin/sh"
      echo "exec \"%{l_prefix}/bin/fzn-gecode\" \"\${1+\$@}\""
    ) >flatzinc
    %{l_shtool} install -c -m 755 \
        flatzinc $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        doc/man/man1/fzn2xcsp.1 \
        doc/man/man1/fzn2xml.1 \
        doc/man/man1/minizinc.1 \
        doc/man/man1/mzn2fzn.1 \
        doc/man/man1/xml2fzn.1 \
        doc/man/man1/solns2dzn.1 \
        doc/man/man1/solns2out.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    ln -s ../../share/gecode/mznlib \
        $RPM_BUILD_ROOT%{l_prefix}/lib/minizinc/gecode
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

