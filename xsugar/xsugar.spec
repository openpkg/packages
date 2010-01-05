##
##  xsugar.spec -- OpenPKG RPM Package Specification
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
Name:         xsugar
Summary:      Bidirectional XML-to-non-XML Syntax Translation
URL:          http://www.brics.dk/xsugar/
Vendor:       University of Aarhus
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        XML
License:      BSD
Version:      20081229
Release:      20090130

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/xsugar/xsugar-all-%{version}.jar

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823, java, java-jdk16
AutoReq:      no
AutoReqProv:  no

%description
    XSugar makes it possible to manage dual syntax for XML languages.
    An XSugar specification is built around a context-free grammar that
    unifies the two syntaxes of a language. Given such a specification,
    the XSugar tool can translate from alternative syntax to XML
    and vice versa. Moreover, the tool statically checks that the
    transformations are reversible (i.e. bidirectional) and that all XML
    documents generated from the alternative syntax are valid according
    to a given XML schema.

%track
    prog xsugar = {
        version   = %{version}
        url       = http://download.openpkg.org/components/versioned/xsugar/
        regex     = xsugar-all-(__VER__)\.jar
    }

%prep
    %setup -q -T -c

%build
    ( echo "#!/bin/sh"
      echo "exec %{l_prefix}/bin/java \\"
      echo "    -Vsun-jdk-1.6 \\"
      echo "    -jar %{l_prefix}/lib/xsugar/xsugar.jar \\"
      echo "    \${1+\"\$@\"}"
    ) >xsugar

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/xsugar
    %{l_shtool} install -c -m 755 \
        xsugar $RPM_BUILD_ROOT%{l_prefix}/bin/xsugar
    %{l_shtool} install -c -m 644 \
        %{SOURCE xsugar-all-%{version}.jar} \
        $RPM_BUILD_ROOT%{l_prefix}/lib/xsugar/xsugar.jar
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

