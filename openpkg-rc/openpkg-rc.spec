##
##  openpkg-rc.spec -- OpenPKG RPM Package Specification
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
Name:         openpkg-rc
Summary:      Run-Command Processor
URL:          http://www.ossp.org/pkg/tool/rc/
Vendor:       Michael Schloh von Bennewitz
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Bootstrapping
License:      GPL
Version:      0.7.3
Release:      20061013

#   list of sources
Source0:      ftp://ftp.ossp.org/pkg/tool/rc/rc-%{version}.tar.gz
Source1:      rc.conf

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20050615, perl
PreReq:       OpenPKG, openpkg >= 20050615
AutoReq:      no
AutoReqProv:  no

%description
    OSSP rc is a run-command processor. Its primary function is to scan
    run-command script files for run-command sections and run the commands
    listed in the sections. Its primary purpose is to be used as a generic
    run-command facility in an operating system or a subsystem like OpenPKG.

%track
    prog openpkg-rc = {
        version   = %{version}
        url       = ftp://ftp.ossp.org/pkg/tool/rc/
        regex     = rc-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n rc-%{version}
    for i in . ./lib_ex/shtool ./lib_popt/shtool; do cp %{l_shtool} $i; done

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/openpkg \
        $RPM_BUILD_ROOT%{l_prefix}/etc/openpkg-rc \
        $RPM_BUILD_ROOT%{l_prefix}/man/man5 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8
    %{l_shtool} install -s -c -m 755 \
        rc $RPM_BUILD_ROOT%{l_prefix}/lib/openpkg/rcng
    %{l_shtool} install -c -m 644 \
        %{SOURCE rc.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.fixme
    %{l_shtool} install -c -m 644 \
        -e 's;RC 1;RC 8;g' \
        -e 's;rc\(.*\)(1);rc\1(8);g' \
        rc.1 $RPM_BUILD_ROOT%{l_prefix}/man/man8/rc.8
    %{l_shtool} install -c -m 644 \
        rc-sample.5 $RPM_BUILD_ROOT%{l_prefix}/man/man5/
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/rc/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

