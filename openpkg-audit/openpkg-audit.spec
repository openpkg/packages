##
##  openpkg-audit.spec -- OpenPKG RPM Specification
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
Name:         openpkg-audit
Summary:      OpenPKG Administration Auditing
URL:          http://www.openpkg.org/
Vendor:       The OpenPKG Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Bootstrap
License:      MIT-style
Version:      0.9.0
Release:      20040701

#   list of sources
Source0:      audit.sh
Source1:      audit-rpm.c

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040701
PreReq:       OpenPKG, openpkg >= 20040701
AutoReq:      no
AutoReqProv:  no

%description
    This is the OpenPKG administration auditing package. It provides
    a wrapper for the "openpkg rpm" command which logs all commands
    the administrator performs on the OpenPKG instance plus a "openpkg
    audit" command as a frontend to the log entries.

%track
    prog openpkg-audit = {
        disabled
        version   = %{version}
        url       = ftp://ftp.openpkg.org/
        regex     = .*
    }

%prep
    %setup -q -T -c

%build
    %{l_cc} %{l_cflags -O} %{l_cppflags} %{l_ldflags} \
        -o rpm %{SOURCE audit-rpm.c}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg-audit \
        $RPM_BUILD_ROOT%{l_prefix}/var/openpkg-audit
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE audit.sh} $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg-audit/
    %{l_shtool} install -c -s -m 755 \
        rpm $RPM_BUILD_ROOT%{l_prefix}/libexec/openpkg-audit/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

