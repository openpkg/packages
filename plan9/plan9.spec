##
##  plan9.spec -- OpenPKG RPM Package Specification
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
Name:         plan9
Summary:      Plan 9 from User Space
URL:          http://swtch.com/plan9port/
Vendor:       Lucent Technologies, Bell Labs, Russ Cox, Google
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Terminal
License:      Lucent Public License, BSD
Version:      20140306
Release:      20160306

#   list of sources
Source0:      https://plan9port.googlecode.com/files/plan9port-%{version}.tgz
Source1:      plan9.sh
Patch0:       plan9.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Plan 9 from User Space (aka plan9port) is a port of many Plan 9
    programs from their native Plan 9 environment to Unix-like operating
    systems. Plan 9 is an operating system from Bell Labs.

%track
    prog plan9 = {
        version   = %{version}
        url       = https://code.google.com/archive/p/plan9port/downloads
        regex     = plan9port-(__VER__)\.tgz
    }

%prep
    %setup -q -n plan9port
    %patch -p0

%build
    #   build programs
    (  echo "CC9='%{l_prefix}/bin/cc'"
       echo "CFLAGS='%{l_cflags -O} %{l_cppflags} -pthread'"
       echo "LDFLAGS='%{l_ldflags} -pthread'"
       echo "FONTSRV=''"
    ) >LOCAL.config
    ./INSTALL -r %{l_prefix}/libexec/plan9

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/plan9

    #   strip down installation tree
    rm -rf src
    rm -f [A-Z]* config install*
    find dist -type f ! -regex ".*\\.png" -print | xargs rm -f
    find . -name .hg -o -name .cvsignore -print | xargs rm -rf
    strip bin/* >/dev/null 2>&1 || true

    #   install programs
    cp -rp * $RPM_BUILD_ROOT%{l_prefix}/libexec/plan9/

    #   install wrapper script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE plan9.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/plan9

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

