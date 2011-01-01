##
##  jarjar.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         jarjar
Summary:      Jar File Manipulator
URL:          http://code.google.com/p/jarjar/
Vendor:       Google Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Archiver
License:      Apache
Version:      1.0
Release:      20100328

#   list of sources
Source0:      http://jarjar.googlecode.com/files/jarjar-%{version}.jar

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, java, JAVA-JDK
PreReq:       OpenPKG, openpkg >= 20100101, java, JAVA-JDK

%description
    Trang ("Translate NG") converts between different schema languages
    for XML. It supports: RELAX NG (XML syntax), RELAX NG compact
    syntax, XML 1.0 DTD and W3C XML Schema (XSD). A schema written in
    any of the supported schema languages can be converted into any of
    the other supported schema languages, except that W3C XML Schema is
    supported for output only, not for input.

%track
    prog jarjar = {
        version   = %{version}
        url       = http://code.google.com/p/jarjar/downloads/list
        regex     = jarjar-(__VER__)\.jar
    }

%prep
    %setup -q -T -c

%build
    ( echo "#!/bin/sh"
      echo "exec %{l_prefix}/bin/java \\"
      echo "    -jar %{l_prefix}/lib/jarjar/jarjar.jar \\"
      echo "    \${1+\"\$@\"}"
    ) >jarjar
    %{l_prefix}/bin/java -jar %{SOURCE jarjar-%{version}.jar} >jarjar.1 2>&1
    %{l_shtool} subst -e 's;java -jar jarjar\.jar;jarjar;' jarjar.1

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/jarjar \
        $RPM_BUILD_ROOT%{l_prefix}/man/cat1
    %{l_shtool} install -c -m 755 \
        jarjar $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        %{SOURCE jarjar-%{version}.jar} \
        $RPM_BUILD_ROOT%{l_prefix}/lib/jarjar/jarjar.jar
    %{l_shtool} install -c -m 644 \
        jarjar.1 $RPM_BUILD_ROOT%{l_prefix}/man/cat1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

