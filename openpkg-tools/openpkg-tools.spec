##
##  openpkg-tools.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         openpkg-tools
Summary:      OpenPKG Tool Chain
URL:          http://www.openpkg.org/
Vendor:       The OpenPKG Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Bootstrapping
License:      MIT
Version:      0.8.78
Release:      20061014

#   package options
%option       with_bf_master  no
%option       with_bf_slave   no

#   list of sources
Source0:      ftp://ftp.openpkg.org/sources/CPY/openpkg-tools/openpkg-tools-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040409
PreReq:       OpenPKG, openpkg >= 20040409, perl
%if "%{with_bf_master}" == "yes"
BuildPreReq:  openpkg >= 20060823
PreReq:       grep, make, openssh, rsync, screen, bash, shtool, coreutils, sed
PreReq:       apache
PreReq:       cfg::with_perl = yes, perl-dbi::with_dbd_sqlite = yes, perl-www
%endif
%if "%{with_bf_slave}" == "yes"
BuildPreReq:  openpkg >= 20060823
PreReq:       grep, make, openssh, rsync, screen, bash, shtool, coreutils, sed
PreReq:       cfg::with_perl = yes
%endif
AutoReq:      no
AutoReqProv:  no

%description
    This is the OpenPKG Tool Chain, a set of add-on commands and
    a Perl Application Programming Interface (API) for OpenPKG.

%track
    prog openpkg-tools = {
        version   = %{version}
        url       = ftp://ftp.openpkg.org/sources/CPY/openpkg-tools/
        regex     = openpkg-tools-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg-tools \
        $RPM_BUILD_ROOT%{l_prefix}/lib/openpkg-tools
    cp -r cmd/*.pl $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg-tools/ || true
    cp -r cmd/*.sh $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg-tools/ || true
    cp -r api/* $RPM_BUILD_ROOT%{l_prefix}/lib/openpkg-tools/     || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

