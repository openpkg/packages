##
##  meta-rdbms.spec -- OpenPKG RPM Specification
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
Name:         meta-rdbms
Summary:      OpenPKG Meta Package: RDBMS
URL:          -
Vendor:       The OpenPKG Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Meta
License:      -
Version:      20040203
Release:      20040203

#   package options
%option       with_rdbms_sqlite yes
%option       with_rdbms_pgsql  no
%option       with_rdbms_mysql  no
%option       with_perl         yes
%option       with_x11          yes

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
%if "%{with_rdbms_sqlite}" == "yes"
PreReq:       sqlite
%endif
%if "%{with_rdbms_pgsql}" == "yes"
PreReq:       postgresql
%if "%{with_perl}" == "yes"
PreReq:       postgresql::with_perl = yes
%endif
%if "%{with_x11}" == "yes"
PreReq:       pgadmin
%endif
%endif
%if "%{with_rdbms_mysql}" == "yes"
PreReq:       mysql
%if "%{with_x11}" == "yes"
PreReq:       mysqlcc
%endif
%endif
%if "%{with_perl}" == "yes"
PreReq:       perl, perl-dbi
%if "%{with_rdbms_pgsql}" == "yes"
PreReq:       perl-dbi::with_dbd_pgsql = yes
%endif
%if "%{with_rdbms_mysql}" == "yes"
PreReq:       perl-dbi::with_dbd_mysql = yes
%endif
%endif
AutoReq:      no
AutoReqProv:  no

%description
    This is the OpenPKG Meta Package for RDBMS. Installing this and its
    referenced packages ensures that all essential packages for working
    with RDBMS are available on a particular platform.

    It references the following packages:
    sqlite*, postgresql*, pgadmin*, mysql*, mysqlcc*, perl*, perl-dbi*

%track
    prog meta-rdbms = {
        disabled
        comment   = "this is a meta-package without any vendor sources"
        url       = http://www.openpkg.org/
        regex     = .*
    }

%prep

%build

%install

%files

%clean

