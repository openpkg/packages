##
##  spring.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2011 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_spring_framework  3.0.5

#   package information
Name:         spring
Summary:      Spring Java Framework
URL:          http://www.springframework.org/
Vendor:       SpringSource
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Library
License:      ASF
Version:      %{V_spring_framework}
Release:      20110731

#   list of sources
Source0:      http://s3.amazonaws.com/dist.springframework.org/release/SPR/spring-framework-%{V_spring_framework}.RELEASE.zip

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, infozip
PreReq:       OpenPKG, openpkg >= 20100101, java

%description
    Spring Framework is the leading full-stack Java/JEE application
    framework. Spring provides the most complete lightweight container,
    a common abstraction layer for transaction management, a JDBC
    abstraction layer, integration with Toplink, Hibernate, JDO,
    and iBATIS SQL Maps, AOP functionality and a flexible MVC web
    application framework.

%track
    prog spring = {
        version   = %{V_spring_framework}
        url       = http://www.springsource.com/download/community
        regex     = spring-framework-(__VER__)\.RELEASE\.zip
    }

%prep
    %setup -q -T -c
    unzip -q -x %{SOURCE0}

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/spring
    cp -rp spring-framework-%{V_spring_framework}.RELEASE/dist/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/spring/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

