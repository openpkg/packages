##
##  gradle.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         gradle
Summary:      Build Utility
URL:          http://www.gradle.org/
Vendor:       Hans Dockter et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Building
License:      Apache
Version:      0.6.1
Release:      20090602

#   list of sources
Source0:      http://dist.codehaus.org/gradle/gradle-%{version}-bin.zip
Source1:      gradle.sh

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, infozip
PreReq:       OpenPKG, openpkg >= 20060823, java, JAVA-JDK
AutoReq:      no
AutoReqProv:  no

%description
    Gradle is a build system which provides: A very flexible general
    purpose build tool like Ant; Switchable, build-by-convention
    frameworks a la Maven (for Java and Groovy projects); Powerful
    support for multi-project builds; Powerful dependency management
    (based on Apache Ivy); Full support for your existing Maven or
    Ivy repository infrastructure; Support for transitive dependency
    management without the need for remote repositories and pom.xml or
    ivy.xml files (optional); Ant tasks as first class citizens; Groovy
    build scripts.

%track
    prog gradle = {
        version   = %{version}
        url       = http://dist.codehaus.org/gradle/
        regex     = gradle-(__VER__)-bin\.zip
    }

%prep
    %setup -q -T -c
    cd ..
    unzip -q -x %{SOURCE0}

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/gradle \
        $RPM_BUILD_ROOT%{l_prefix}/share/gradle
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE gradle.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/gradle
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        lib/*.jar \
        $RPM_BUILD_ROOT%{l_prefix}/lib/gradle/
    %{l_shtool} install -c -m 644 \
        docs/userguide/userguide.pdf \
        $RPM_BUILD_ROOT%{l_prefix}/share/gradle/gradle.pdf
    ( cd $RPM_BUILD_ROOT%{l_prefix}/lib/gradle
      ln -s . lib
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%doc %{l_prefix}/share/gradle/gradle.pdf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

