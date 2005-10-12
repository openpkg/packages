##
##  flexelint.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         flexelint
Summary:      Flexible C/C++ Lint
URL:          http://www.gimpel.com/html/flex.htm
Vendor:       Gimpel Software
Packager:     OpenPKG
Distribution: OpenPKG
Class:        EVAL
Group:        Language
License:      Commercial
Version:      8.00t
Release:      20051012

#   list of sources
Source0:      http://www.gimpel.com/::/flexelint-%{version}.tar.gz
Source1:      http://www.gimpel.com/html/pub80/env-xml.lnt
Source2:      http://www.gimpel.com/html/pub80/lib-nstd.lnt
Source3:      flexelint.sh
Source4:      flexelint.lnt
Source5:      flexelint.txt
Patch0:       flexelint.patch
%NoSource     0

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
     FlexeLint is a flexible C/C++ source code checker. It thoroughly
     checks C/C++ source code for bugs, glitches, inconsistencies,
     unportable constructs, and much more.

%track
    prog flexelint = {
        comment   = "rse: commercial product, no direct download possible"
        version   = %{version}
        url       = http://www.gimpel.com/html/ptch80.htm
        regex     = to\s+(8.00[a-z])
    }

%prep
    %setup -q
    %patch -p0

    #   fixup directory permissions, so RPM can remove the files later on
    find . -type d -print | xargs chmod u+w

%build
    #   build program from obfuscated source code
    ( cd src
      %{l_cc} %{l_cflags -O} -I. -o flexelint *.c
    ) || exit $?

%install
    #   create installation hierarchy
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/flexelint \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/flexelint \
        $RPM_BUILD_ROOT%{l_prefix}/include/flexelint \
        $RPM_BUILD_ROOT%{l_prefix}/share/flexelint/doc \
        $RPM_BUILD_ROOT%{l_prefix}/share/flexelint/lnt \
        $RPM_BUILD_ROOT%{l_prefix}/man/cat1

    #   install program and run-time wrapper
    %{l_shtool} install -c -s -m 755 \
        src/flexelint $RPM_BUILD_ROOT%{l_prefix}/libexec/flexelint/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE flexelint.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/flexelint

    #   install minimum manual page and reference document
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE flexelint.txt} $RPM_BUILD_ROOT%{l_prefix}/man/cat1/flexelint.1
    %{l_shtool} install -c -m 644 \
        flex.pdf $RPM_BUILD_ROOT%{l_prefix}/share/flexelint/doc/flexelint.pdf

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE flexelint.lnt} $RPM_BUILD_ROOT%{l_prefix}/etc/flexelint/

    #   install additional prepared configurations
    ( cd supp
      cp -r ansi posix $RPM_BUILD_ROOT%{l_prefix}/include/flexelint/
      %{l_shtool} install -c -m 644 \
          generic/co.lnt $RPM_BUILD_ROOT%{l_prefix}/share/flexelint/lnt/co-generic.lnt
      %{l_shtool} install -c -m 644 \
          linux/co-gnu3.lnt $RPM_BUILD_ROOT%{l_prefix}/share/flexelint/lnt/co-gcc.lnt
      %{l_shtool} install -c -m 644 \
          sun/co-sun6.lnt $RPM_BUILD_ROOT%{l_prefix}/share/flexelint/lnt/co-sun.lnt
      %{l_shtool} install -c -m 644 \
          hp/co-hpacc.lnt $RPM_BUILD_ROOT%{l_prefix}/share/flexelint/lnt/co-hpacc.lnt
      %{l_shtool} install -c -m 644 \
          unix/co-unix.lnt unix/lib-curs.lnt stl/lib-stl.lnt \
          $RPM_BUILD_ROOT%{l_prefix}/share/flexelint/lnt/
      %{l_shtool} install -c -m 644 \
          %{SOURCE env-xml.lnt} %{SOURCE lib-nstd.lnt} \
          $RPM_BUILD_ROOT%{l_prefix}/share/flexelint/lnt/
    ) || exit $?

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/flexelint/flexelint.lnt' \
        '%doc %{l_prefix}/share/flexelint/doc/flexelint.pdf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

