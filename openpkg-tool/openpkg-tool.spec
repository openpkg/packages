##
##  openpkg-tool.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
##
##  Permission to use, copy, modify, and distribute this software for
##  any purpose with or without fee is hereby granted, provided that
##  the above copyright notice and this permission notice appear in all
##  copies.
##
##  THIS SOFTWARE IS PROVIDED AS IS'' AND ANY EXPRESSED OR IMPLIED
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
Name:         openpkg-tool
Summary:      OpenPKG Tool
URL:          http://www.openpkg.org/
Vendor:       The OpenPKG Project
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Bootstrapping
License:      GPL
Version:      20021127
Release:      20021127

#   list of sources
Source0:      openpkg.sh
Source1:      openpkg-index.pl
Source2:      openpkg-build.pl
Source3:      openpkg.pod
Source4:      Makefile

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, make, perl
PreReq:       OpenPKG, openpkg >= 20020206, perl
AutoReq:      no
AutoReqProv:  no

%description
    The OpenPKG tool is a helper utility for managing an OpenPKG instance.

%prep
    %setup -c -T
    cp -f %{SOURCE0} .
    cp -f %{SOURCE1} .
    cp -f %{SOURCE2} .
    cp -f %{SOURCE3} .
    cp -f %{SOURCE4} .

%build
    %{l_shtool} subst \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@version@;%{version};g' \
        openpkg.pod
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/openpkg \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@version@;%{version};g' \
        openpkg.sh $RPM_BUILD_ROOT%{l_prefix}/bin/openpkg
    %{l_shtool} install -c -m 644 \
        openpkg.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        openpkg-index.pl \
        $RPM_BUILD_ROOT%{l_prefix}/lib/openpkg/
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        openpkg-build.pl \
        $RPM_BUILD_ROOT%{l_prefix}/lib/openpkg/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/openpkg'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

