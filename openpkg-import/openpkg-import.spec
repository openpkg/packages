##
##  openpkg-import.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
Name:         openpkg-import
Summary:      OpenPKG Operating System Import
URL:          http://cvs.openpkg.org/rlog?f=openpkg-src/openpkg-import/openpkg-import.spec
Vendor:       The OpenPKG Project
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        System
License:      GPL
Version:      20031006
Release:      20031006

#   package options
%option       with_mta no

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030908
PreReq:       OpenPKG, openpkg >= 20030908
AutoReq:      no
AutoReqProv:  no
%if "%{with_mta}" == "yes"
Provides:     MTA
Conflicts:    exim, postfix, sendmail, ssmtp
%endif

%description
    openpkg-import makes selected Operating System functionality
    available inside a OpenPKG instance.

%prep

%build

%install
    rm -rf $RPM_BUILD_ROOT

%if "%{with_mta}" == "no"
    #   sanity check
    echo "no system functionality selected for import." |\
        %{l_rpmtool} msg -b -t error 1>&2
    exit 1
%endif

%if "%{with_mta}" != "no"
    #   with_MTA hunts for sendmail
    sendmail="%{with_mta}"
    if [ ".$sendmail" = .yes ]; then
        sendmail=`%{l_shtool} path -p/bin:/usr/bin:/sbin:/usr/sbin:/usr/lib sendmail`
    fi
    if [ ! -x "$sendmail" ]; then
        echo "MTA requested; sendmail hunted; no executable found." |\
            %{l_rpmtool} msg -b -t error 1>&2
        exit 1
    fi
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin
    ln -s $sendmail \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/sendmail
%endif

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

