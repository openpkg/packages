##
##  pccts.spec -- OpenPKG RPM Specification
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

#   package information
Name:         pccts
Summary:      Purdue Compiler-Compiler Tool Set
URL:          http://www.polhode.com/pccts.html
Vendor:       Terence J. Parr
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Language
License:      GPL
Version:      1.33mr33
Release:      20040207

#   list of sources
Source0:      http://www.polhode.com/pccts133mr.zip
Source1:      http://www.antlr.org/papers/pcctsbk.pdf
Patch0:       pccts.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, infozip
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    PCCTS (Purdue Compiler-Compiler Tool Set) is recursive-descent
    parser generator supporting LL(k>=1) grammars and arbitrary
    lookahead with backtracking.

%track
    prog pccts = {
        disabled
        comment   = "rse: non-versioned distribution file only"
        version   = %{version}
        url       = http://www.polhode.com/pccts.html
        regex     = pccts(__VERSION)\.zip
    }

%prep
    %setup -T -c
    %{l_prefix}/bin/unzip -q -x %{SOURCE0}
    %patch -p0

%build
    cd pccts
    %{l_make} %{l_mflags -O} \
        CC="%{l_cc}" COPT="%{l_cflags -O}"

%install
    rm -rf $RPM_BUILD_ROOT
    cd pccts
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/pccts
    rm bin/empty*
    %{l_shtool} install -c -s -m 755 \
        bin/* $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        */*.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        %{SOURCE pcctsbk.pdf} $RPM_BUILD_ROOT%{l_prefix}/share/pccts/
    cd ..
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

