##
##  supose.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   package versions
%define       V_opkg   0.6.2
%define       V_dist   0.6.2
%define       V_area   60
%define       V_subdir 0.6.2-512

#   package information
Name:         supose
Summary:      Subversion Repository Searching Tool
URL:          http://supose.soebes.de/projects/show/supose
Vendor:       SoEBeS
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        SCM
License:      GPL
Version:      %{V_opkg}
Release:      20100612

#   list of sources
Source0:      http://redmine.soebes.de/attachments/download/%{V_area}/supose-%{V_dist}-bin-unix.tar.gz
Source1:      supose.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, java, JAVA-JDK

%description
    SupoSE is a remote-scanning search engine for Subversion
    repositories. It supports scanning and indexing Microsoft Office
    format documents stored in a Subversion repository, too.

%track
    prog supose = {
        version   = %{V_dist}
        url       = http://redmine.soebes.de/projects/list_files/supose
        regex     = supose-(__VER__)-bin-unix\.tar\.gz
    }

%prep
    %setup -q -n supose-%{V_subdir}

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/supose
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE supose.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/supose
    %{l_shtool} install -c -m 644 \
        lib/*.jar $RPM_BUILD_ROOT%{l_prefix}/libexec/supose/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

