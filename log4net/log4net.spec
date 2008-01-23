##
##  log4net.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         log4net
Summary:      Logging Services for .NET
URL:          http://logging.apache.org/log4net
Vendor:       Apache
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Libraries
License:      Apache Software License
Version:      1.2.10
Release:      20080123

#   list of sources
Source0:      http://people.apache.org/dist/incubator/log4net/%{version}/incubating-log4net-%{version}.zip

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, mono, nant, infozip
PreReq:       OpenPKG, openpkg >= 20060823, mono
AutoReq:      no
AutoReqProv:  no

%description
    log4net is a tool to help the programmer output log statements to a
    variety of output targets. log4net is a port of the excellent log4j
    framework to the .NET runtime.

%track
    prog log4net = {
        version   = %{version}
        url       = http://people.apache.org/dist/incubator/log4net/
        regex     = (__VER__)/
    }

%prep
    %setup -c -T -n log4net-%{version}
    %{l_prefix}/bin/unzip -q -x %{SOURCE0}
    mv log4net-%{version}/* .
    rmdir log4net-%{version}
    %{l_prefix}/bin/sn -k log4net.snk

%build
    %{l_prefix}/bin/nant -buildfile:log4net.build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/nant -buildfile:log4net.build -projecthelp
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

