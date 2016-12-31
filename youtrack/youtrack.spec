##
##  youtrack.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_opkg 5.2.5
%define       V_dist 5.2.5-8823

#   package information
Name:         youtrack
Summary:      Agile Issue Tracking
URL:          http://www.jetbrains.com/youtrack/
Vendor:       JetBrains
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Ticketing
License:      Commercial
Version:      %{V_opkg}
Release:      20140830

#   list of sources
Source0:      http://download.jetbrains.com/charisma/youtrack-%{V_dist}.war

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, infozip
PreReq:       OpenPKG, openpkg >= 20160101
PreReq:       java, JAVA-JDK
PreReq:       tomcat

%description
    YouTrack is a Web-based bug tracker and issue tracking system
    developed by JetBrains. It focuses on query-based issue search with
    auto-completion, manipulating issues in batches, customizing the set
    of issue attributes and creating custom workflows, and implements a
    keyboard-centric approach.

%track
    prog youtrack = {
        version   = %{V_dist}
        url       = http://www.jetbrains.com/youtrack/download/get_youtrack.html
        regex     = youtrack-(__VER__)\.war
    }

%prep
    %setup -q -T -c

%build
    #   unpack WAR container
    mkdir youtrack
    cd youtrack
    unzip -q -x %{SOURCE0}

    #   patch application
    %{l_shtool} subst \
        -e 's;${user.home}/teamsysdata-backup;%{l_prefix}/var/youtrack/db.bak;g' \
        -e 's;${user.home}/teamsysdata;%{l_prefix}/var/youtrack/db;g' \
        WEB-INF/web.xml

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/tomcat/webapps/youtrack \
        $RPM_BUILD_ROOT%{l_prefix}/var/youtrack/db.bak \
        $RPM_BUILD_ROOT%{l_prefix}/var/youtrack/db

    #   install application into application server area
    cp -rp youtrack $RPM_BUILD_ROOT%{l_prefix}/var/tomcat/webapps/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/youtrack/db' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/youtrack/db.bak' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/tomcat/webapps/*' \
        '%not %dir %{l_prefix}/var/tomcat/webapps' \
        '%not %dir %{l_prefix}/var/tomcat'

%files -f files

%clean

%post
    #   after upgrade, restart application server
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} tomcat status 2>/dev/null`
    [ ".$tomcat_active" = .yes ] && %{l_rc} tomcat restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    if [ $1 -eq 0 ]; then
        rm -rf $RPM_INSTALL_PREFIX/var/youtrack/db*/*           >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/var/tomcat/log/youtrack*log  >/dev/null 2>&1 || true
    fi
    exit 0

