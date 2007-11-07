##
##  cup.spec -- OpenPKG RPM Package Specification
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
Name:         cup
Summary:      LALR Parser Generator for Java
URL:          http://www2.cs.tum.edu/projects/cup/
Vendor:       Scott Hudson et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CompilerCompiler
License:      Open Source
Version:      11a
Release:      20071107

#   list of sources
Source0:      http://www2.cs.tum.edu/projects/cup/java-cup-%{version}.jar
Source1:      http://www2.cs.tum.edu/projects/cup/java-cup-%{version}-runtime.jar

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823, java
AutoReq:      no
AutoReqProv:  no

%description
    CUP is a LALR parser generator for the Java programming language.

%track
    prog cup = {
        version   = %{version}
        url       = http://www2.cs.tum.edu/projects/cup/
        regex     = java-cup-(__VER__)\.jar
    }

%prep
    %setup -q -T -c

%build
    ( echo "#!/bin/sh"
      echo "exec %{l_prefix}/bin/java -Vsun-jdk \\%{l_nil}"
      echo "    -jar %{l_prefix}/libexec/cup/cup.jar \\%{l_nil}"
      echo "    \${1+\"\$@\"}"
    ) >cup

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/cup \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/cup
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        cup $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        %{SOURCE java-cup-%{version}.jar} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/cup/cup.jar
    %{l_shtool} install -c -m 644 \
        %{SOURCE java-cup-%{version}-runtime.jar} \
        $RPM_BUILD_ROOT%{l_prefix}/lib/cup/cup.jar
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

