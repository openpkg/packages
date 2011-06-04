##
##  sbt.spec -- OpenPKG RPM Package Specification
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
%define       V_sbt  0.10.0
%define       V_git  f38f599

#   package information
Name:         sbt
Summary:      Simple Build Tool
URL:          https://github.com/harrah/xsbt/
Vendor:       Mark Harrah
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Building
License:      GPL
Version:      %{V_sbt}
Release:      20110604

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/sbt/sbt-launch-%{V_sbt}.jar
Source1:      sbt.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101
PreReq:       java, JAVA-JDK

%description
    Simple Build Tool (SBT) is a simple build tool for Scala projects.

%track
    prog sbt = {
        version   = %{version}
        url       = https://github.com/harrah/xsbt/downloads
        regex     = /zipball/v(\d+\.\d+\.\d+)
    }

%prep
    %setup -q -T -c

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/sbt
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE sbt.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/sbt
    %{l_shtool} install -c -m 644 \
        %{SOURCE sbt-launch-%{V_sbt}.jar} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/sbt/sbt.jar
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

