##
##  stunner.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
%define       V_stunner_base  0.4.0
%define       V_stunner_snap  20220711

#   package information
Name:         stunner
Summary:      STUN/TURN Client Tool
URL:          https://github.com/firefart/stunner
Vendor:       Christian Mehlmauer
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      CC-BY-SA
Version:      %{V_stunner_base}.%{V_stunner_snap}
Release:      20220711

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/stunner/stunner-%{V_stunner_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    This is a Go YAML tool.

%track
    prog stunner:base = {
        version   = %{V_stunner_base}
        url       = https://github.com/firefart/stunner/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }
    prog stunner:snap = {
        version   = %{V_stunner_snap}
        url       = http://download.openpkg.org/components/versioned/stunner/
        regex     = stunner-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n stunner

%build
    #   build program
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/firefart/stunner
    go build -v -o stunner .

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/firefart/stunner/stunner \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

