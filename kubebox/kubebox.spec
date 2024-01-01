##
##  kubebox.spec -- OpenPKG RPM Package Specification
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
%define       V_kubebox      0.10.0
%define       V_kubebox_snap 20220409

#   package information
Name:         kubebox
Summary:      Kubernetes Terminal/Web User Interface
URL:          https://github.com/astefanutti/kubebox
Vendor:       Antonin Stefanutti
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      MIT
Version:      %{V_kubebox}
Release:      20220409

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/kubebox/kubebox-%{V_kubebox}-%{V_kubebox_snap}.tar.gz
Source1:      kubebox.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    Kubebox is a terminal/web based user interface for Kubernetes.

%track
    prog kubebox:release = {
        version   = %{V_kubebox}
        url       = https://github.com/astefanutti/kubebox/releases
        regex     = (__VER__)\.tar\.gz
    }
    prog kubebox:snapshot = {
        version   = %{V_kubebox}-%{V_kubebox_snap}
        url       = http://download.openpkg.org/components/versioned/kubebox/
        regex     = kubebox-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    #   %{l_prefix}/bin/node-openpkg squeeze -n "default:safe"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/kubebox
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE kubebox.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/kubebox
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/kubebox/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

