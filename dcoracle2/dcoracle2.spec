##
##  dcoracle2.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         dcoracle2
Summary:      DCOracle2 Oracle Database Bindings for Python
URL:          http://www.zope.org/Members/matt/dco2/
Vendor:       Matt Kromer
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Language
License:      Open Source
Version:      1.2
Release:      20040207

#   list of sources
Source0:      http://www.zope.org/Members/matt/dco2/DCOracle2-%{version}.tgz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, python, ORACLE
PreReq:       OpenPKG, openpkg >= 20040130, python, ORACLE
AutoReq:      no
AutoReqProv:  no

%description
    DCOracle2 is a Python DB API 2.0 adapter for Oracle 8. Based on the Oracle
    8 OCI, DCOracle2 overcomes limitations of DCOracle which prevent new OCI 8
    features from functioning (LOBs).

%track
    prog dcoracle2 = {
        version   = %{version}
        url       = http://www.zope.org/Members/matt/dco2/
        regex     = DCOracle2-(\d+\.[\d\.]+)\.tgz
    }

%prep
    %setup -q -n DCOracle2
    %{l_shtool} subst \
        -e 's;^\(PYTHON=\).*$;\1 %{l_prefix}/bin/python;' \
        Makefile

%build
    ( ORACLE_HOME="`%{l_prefix}/etc/rc --query oracle_home`"
      export ORACLE_HOME
      MAKE="%{l_make}" %{l_make} %{l_mflags -O} DCOracle2/dco2.so
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}
    ( ORACLE_HOME="`%{l_prefix}/etc/rc --query oracle_home`"
      export ORACLE_HOME
      %{l_prefix}/bin/python setup.py install --root=$RPM_BUILD_ROOT
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

