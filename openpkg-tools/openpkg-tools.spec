##
##  openpkg-tools.spec -- OpenPKG RPM Specification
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
Name:         openpkg-tools
Summary:      OpenPKG Tool Chain
URL:          http://www.openpkg.org/
Vendor:       The OpenPKG Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Bootstrapping
License:      MIT
Version:      0.8.32
Release:      20050224

#   package options
%option       with_bf        no

#   list of sources
Source0:      ftp://ftp.openpkg.org/sources/CPY/openpkg-tools/openpkg-tools-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040409
PreReq:       OpenPKG, openpkg >= 20040409, perl
%if "%{with_bf}" == "yes"
PreReq:       apache, grep, make, openssh, cfg, perl-dbi::with_dbd_sqlite = yes, rsync, screen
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
    cp -r cmd/* $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg-tools/ || true
    cp -r api/* $RPM_BUILD_ROOT%{l_prefix}/lib/openpkg-tools/     || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

