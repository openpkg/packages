##
##  cttl.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg   3.01
%define       V_dist   301
%define       V_subdir 301

#   package information
Name:         cttl
Summary:      Common Text Transformation Library (CTTL)
URL:          http://cttl.sourceforge.net/
Vendor:       Igor Kholodov
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CompilerCompiler
License:      LGPL
Version:      %{V_opkg}
Release:      20090824

#   list of sources
Source0:      http://switch.dl.sourceforge.net/cttl/cttl%{V_dist}.zip

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, infozip
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    Common Text Transformation Library (CTTL) is a library of C++
    classes and functions to parse and modify STL strings. CTTL
    substring classes may be compared, inserted, replaced, and parsed
    with EBNF grammars. Compiled program implements recursive descent
    LL(INF) parser.

%track
    prog cttl = {
        version   = %{V_dist}
        url       = http://sourceforge.net/projects/cttl/files/
        regex     = cttl(__VER__)\.zip
    }

%prep
    %setup -q -T -c -n cttl%{V_subdir}
    cd ..
    unzip -q -x %{SOURCE0}

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/cttl \
        $RPM_BUILD_ROOT%{l_prefix}/include/cttl/lambda
    %{l_shtool} install -c -m 644 \
        cttl/* $RPM_BUILD_ROOT%{l_prefix}/include/cttl/
    %{l_shtool} install -c -m 644 \
        lambda/* $RPM_BUILD_ROOT%{l_prefix}/include/cttl/lambda/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

