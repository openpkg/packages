##
##  openpkg-tool.spec -- OpenPKG RPM Specification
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

#   package information
Name:         openpkg-tool
Summary:      OpenPKG Maintenance Tool
URL:          http://www.openpkg.org/
Vendor:       The OpenPKG Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Bootstrapping
License:      GPL
Version:      20040217
Release:      20040217

#   list of sources
Source0:      openpkg-index.pl
Source1:      openpkg-index.pod
Source2:      openpkg-index.1
Source3:      openpkg-build.pl
Source4:      openpkg-build.pod
Source5:      openpkg-build.1
Source6:      Makefile

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040217
PreReq:       OpenPKG, openpkg >= 20040217
AutoReq:      no
AutoReqProv:  no

%description
    The OpenPKG tool is a frontend for maintaining an OpenPKG instance.
    It currently provides indexing of RPM files ("openpkg index") and
    automated recursive from-scratch installation and updating of
    existing RPM packages ("openpkg build").

%prep
    %setup -c -T

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE openpkg-index.pl} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg/index.pl
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE openpkg-build.pl} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg/build.pl
    %{l_shtool} install -c -m 644 \
        -e 's;XX-VERSION-XX;%{version};g' \
        %{SOURCE openpkg-index.1} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg/index.1
    %{l_shtool} install -c -m 644 \
        -e 's;XX-VERSION-XX;%{version};g' \
        %{SOURCE openpkg-build.1} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg/build.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/libexec/openpkg'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

