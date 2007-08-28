##
##  jode.spec -- OpenPKG RPM Package Specification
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
Name:         jode
Summary:      Java Decompiler
URL:          http://jode.sourceforge.net/
Vendor:       Jochen Hoenicke
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      GPL/LGPL
Version:      20070828
Release:      20070828

#   list of sources
Source0:      ftp://ftp.openpkg.org/sources/CPY/jode/jode-%{version}.tar.gz
Source1:      jode.sh

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, java, ant
PreReq:       OpenPKG, openpkg >= 20060823, java
AutoReq:      no
AutoReqProv:  no

%description
    JODE is decompiler and optimizer for Java. The decompiler reads in
    Java .class bytecode files and produces something similar to the
    original Java .java source file.

%track
    prog jode = {
        version   = %{version}
        url       = ftp://ftp.openpkg.org/sources/CPY/jode/
        regex     = jode-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n jode

%build
    %{l_shtool} subst \
        -e 's;@VERSION@;%{version};g' \
        src/net/sf/jode/GlobalOptions.java
    ant
    ( cd build
      jar -cf jode.jar net
    ) || exit $?
    cp lib/java-getopt-*.jar build/java-getopt.jar

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/jode
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE jode.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/jode
    %{l_shtool} install -c -m 644 \
        build/*.jar $RPM_BUILD_ROOT%{l_prefix}/libexec/jode/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

