##
##  artillery.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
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
%define       V_artillery      1.6.0.29
%define       V_artillery_base 1.6.0-29
%define       V_artillery_snap 20200101

#   package information
Name:         artillery
Summary:      Web Load Testing Toolkit
URL:          https://artillery.io/
Vendor:       Shoreditch Ops
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MPL
Version:      %{V_artillery}
Release:      20200101

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/artillery/artillery-%{V_artillery_base}-%{V_artillery_snap}.tar.xz
Source1:      artillery.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    Artillery is a modern, powerful, easy-to-use load-testing toolkit.
    Artillery has a strong focus on developer happiness & ease of use,
    and a batteries-included philosophy. Our goal is to help developers
    build faster, more resilient and more scalable applications.

%track
    prog artillery = {
        version   = %{V_artillery_base}-%{V_artillery_snap}
        url       = http://download.openpkg.org/components/versioned/artillery/
        regex     = artillery-(__VER__-\d+-\d+)\.tar\.xz
    }

%prep
    %setup -q -c

%build
    %{l_prefix}/bin/node-openpkg squeeze -n "default:safe"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/artillery
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE artillery.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/artillery
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/artillery/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

