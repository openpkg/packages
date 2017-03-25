##
##  nats-top.spec -- OpenPKG RPM Package Specification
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

#   package information
%define       V_nats_top_base  0.3.2
%define       V_nats_top_snap  20170325

#   package information
Name:         nats-top
Summary:      NATS Process Monitoring Tool
URL:          https://github.com/nats-io/nats-top
Vendor:       Apcera Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Terminal
License:      MIT
Version:      %{V_nats_top_base}.%{V_nats_top_snap}
Release:      20170325

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/nats/nats-top-%{V_nats_top_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    nats-top is a top(1)-like tool for monitoring NATS servers.

%track
    prog nats-top = {
        version   = %{V_nats_top_base}
        url       = https://github.com/nats-io/nats-top/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n nats-top

%build
    #   build programs
    (   export GOPATH=`pwd`
        cd $GOPATH/src/github.com/nats-io/nats-top
        go build -x
    ) || exit $?

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install programs
    %{l_shtool} install -c -s -m 755 \
        src/github.com/nats-io/nats-top/nats-top \
        $RPM_BUILD_ROOT%{l_prefix}/bin/nats-top

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

