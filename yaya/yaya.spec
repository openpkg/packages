##
##  yaya.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2022 OpenPKG Project <http://openpkg.org/>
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
%define       V_yaya_base 0.19
%define       V_yaya_snap 20220526

#   package information
Name:         yaya
Summary:      Yet Another YARA Automaton (YAYA)
URL:          https://github.com/EFForg/yaya
Vendor:       EFF
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      GPL
Version:      %{V_yaya_base}.%{V_yaya_snap}
Release:      20220722

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/yaya/yaya-%{V_yaya_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go, pkgconfig
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  yara
PreReq:       yara

%description
    YAYA (Yet Another Yara Automaton) automatically curates Open Source
    YARA rules and run scans.

%track
    prog yaya:release = {
        version   = %{V_yaya_base}
        url       = https://github.com/EFForg/yaya/releases
        regex     = (\d+\.\d+)-beta\.tar\.gz
    }
    prog yaya:snapshot = {
        version   = %{V_yaya_snap}
        url       = http://download.openpkg.org/components/versioned/yaya/
        regex     = yaya-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n yaya

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/EFForg/yaya
    go build -v -o yaya

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/EFForg/yaya/yaya \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

