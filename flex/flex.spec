##
##  flex.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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

#   package options
%ifndef       with_unstable
%define       with_unstable    no
%endif

#   package versions
%define       V_stable         2.5.4a
%define       V_stable_maj     2.5.4
%define       V_stable_min     a
%define       V_unstable       2.5.6s20020319
%define       V_unstable_maj   2.5.6
%define       V_unstable_min   2002-03-19

#   package information
Name:         flex
Summary:      Fast Lexical Analyzer Generator
URL:          http://www.gnu.org/software/flex/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG [REL]
Group:        Language
License:      BSD
%if "%{with_unstable}" == "yes"
Version:      %{V_unstable}
%else
Version:      %{V_stable}
%endif
Release:      20020320

#   list of sources
%if "%{with_unstable}" == "yes"
Source0:      http://astro.temple.edu/~john43/flex/flex-%{V_unstable_maj}-developer-%{V_unstable_min}.tar.gz
%else
Source0:      ftp://ftp.gnu.org/non-gnu/flex/flex-%{V_stable}.tar.gz
%endif

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, bison, make
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no

%description
    Flex is a tool for generating scanners: programs which recognized lexical
    patterns in text. flex reads the given input files for a description of a
    scanner to generate. The description is in the form of pairs of regular
    expressions and C code, called rules. flex generates as output a C source
    file, lex.yy.c, which defines a routine yylex(). This file is compiled and
    linked with the -lfl library to produce an executable. When the executable
    is run, it analyzes its input for occurrences of the regular expressions.
    Whenever it finds one, it executes the corresponding C code.

    Options: with_unstable=%{with_unstable}

%prep
%if "%{with_unstable}" == "yes"
    %setup -q -n flex-%{V_unstable_maj}
%else
    %setup -q -n flex-%{V_stable_maj}
%endif

%build
    PATH="%{l_prefix}/bin:%{l_prefix}/sbin:$PATH"
    export PATH
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=$RPM_BUILD_ROOT%{l_prefix}
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/flex++
    ln $RPM_BUILD_ROOT%{l_prefix}/bin/flex \
       $RPM_BUILD_ROOT%{l_prefix}/bin/flex++
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

