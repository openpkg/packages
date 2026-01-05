##
##  vlt.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2026 OpenPKG Project <http://openpkg.org/>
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
%define       V_vlt      0.0.0
%define       V_vlt_date 20250201
%define       V_vlt_dist 0.0.0-0.1738343208096-20250201

#   package information
Name:         vlt
Summary:      Upgrade Package Dependencies
URL:          https://github.com/rse/vlt
Vendor:       Dr. Ralf S. Engelschall
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Development
License:      MIT
Version:      %{V_vlt}.%{V_vlt_date}
Release:      20250201

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/vlt/vlt-%{V_vlt_dist}.tar.gz
Source1:      vlt.sh
Source2:      vlr.sh
Source3:      vlx.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    This is the VLT package manager.

%track
    prog vlt = {
        version   = %{V_vlt_dist}
        url       = http://download.openpkg.org/components/versioned/vlt/
        regex     = vlt-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    %{l_prefix}/bin/node-openpkg squeeze -n "default:safe"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/vlt
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE vlt.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/vlt
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE vlr.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/vlr
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE vlx.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/vlx
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/vlt/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

