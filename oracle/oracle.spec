##
##  oracle.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         oracle
Summary:      Information Resource for ORACLE
URL:          -
Vendor:       The OpenPKG Project
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Meta
License:      PD
Version:      20030207
Release:      20030207

#   package options
%option       with_oracle_base  /opt/oracle
%option       with_oracle_home  /opt/oracle/product/oracle

#   list of sources
Source0:      rc.oracle

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no
Provides:     ORACLE

%description
    This is the information resource package for ORACLE.

%prep

%build

%install
    rm -rf $RPM_BUILD_ROOT

    #   check paths to ORACLE
    l_oracle_base="%{with_oracle_base}"
    l_oracle_home="%{with_oracle_home}"
    if [ ! -d "$l_oracle_base" ]; then
       ( echo "ORACLE_BASE directory $l_oracle_base not found."
         echo "Please provide correct path with RPM option with_oracle_base"
       ) | %{l_rpmtool} msg -b -t error
       exit 1
    fi
    if [ ! -d "$l_oracle_home" ]; then
       ( echo "ORACLE_HOME directory $l_oracle_home not found."
         echo "Please provide correct path with RPM option with_oracle_home"
       ) | %{l_rpmtool} msg -b -t error
       exit 1
    fi

    #   install rc file
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e "s;@l_oracle_base@;${l_oracle_base};g" \
        -e "s;@l_oracle_home@;${l_oracle_home};g" \
        %{SOURCE rc.oracle} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

