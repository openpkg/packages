##
##  h2.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_vers 1.2.128
%define       V_date 2010-01-30

#   package information
Name:         h2
Summary:      H2 Database Engine
URL:          http://www.h2database.com/
Vendor:       H2 Group
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        RDBMS
License:      MPL/EPL
Version:      %{V_vers}
Release:      20100204

#   list of sources
Source0:      http://www.h2database.com/h2-%{V_date}.zip
Source1:      h2.sh
Source2:      rc.h2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101, java, JAVA-JDK
AutoReq:      no
AutoReqProv:  no

%description
    H2 is a Java SQL-based RDBMS. The main features of H2 are: very
    fast, open source, JDBC API; embedded and server modes, in-memory
    databases; browser based Console application; and small footprint.

%track
    prog h2 = {
        version   = %{V_date}
        url       = http://www.h2database.com/html/download.html
        regex     = h2-(__VER__)\.zip
    }

%prep
    %setup -q -n h2

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/lib/h2 \
        $RPM_BUILD_ROOT%{l_prefix}/var/h2/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/h2/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/h2/db
    %{l_shtool} install -c -m 644 \
        bin/h2-*.jar $RPM_BUILD_ROOT%{l_prefix}/lib/h2/h2.jar
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE h2.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/h2
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.h2} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/h2/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

