##
##  ecj.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_opkg 3.4M1
%define       V_dist S-3.4M1-200708091105

#   package information
Name:         ecj
Summary:      Eclipse Compiler for Java (ECJ)
URL:          http://www.eclipse.org/
Vendor:       IBM, Eclipse
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      EPL
Version:      %{V_opkg}
Release:      20070826

#   list of sources
Source0:      http://download.eclipse.org/eclipse/downloads/drops/%{V_dist}/ecj.jar

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823, gcc, gcc::with_java = yes
AutoReq:      no
AutoReqProv:  no

%description
    Eclipse Compiler for Java (ECJ) is a free stand-alone compiler
    for the Java 1.3/1.4/1.5/1.6 language which passes the Java
    Compatibility Kit (JCK). It is part of the Java Development Tools
    (JDT) from Eclipse.

%track
    prog ecj = {
        version   = %{version}
        url       = http://download.eclipse.org/eclipse/downloads/
        regex     = Stream\s+Stable\sBuild.+?drops/S-(__VER__)-
    }

%prep
    %setup -q -T -c

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/ecj
    ( echo "#!/bin/sh"
      echo "exec %{l_prefix}/bin/gij \\%{l_nil}"
      echo "  -jar %{l_prefix}/libexec/ecj/ecj.jar \\%{l_nil}"
      echo "  \"\$@\""
    ) >ecj.sh
    %{l_shtool} install -c -m 755 \
        ecj.sh $RPM_BUILD_ROOT%{l_prefix}/bin/ecj
    %{l_shtool} install -c -m 644 \
        %{SOURCE ecj.jar} $RPM_BUILD_ROOT%{l_prefix}/libexec/ecj/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

