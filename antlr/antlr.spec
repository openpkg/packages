##
##  antlr.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_antlr          3.2
%define       V_antlrworks     1.3.1

#   package information
Name:         antlr
Summary:      ANother Tool for Language Recognition (ANTLR)
URL:          http://www.antlr.org/
Vendor:       Terence Parr
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CompilerCompiler
License:      GPL
Version:      %{V_antlr}
Release:      20091121

#   list of sources
Source0:      http://www.antlr.org/download/antlr-%{V_antlr}.jar
Source1:      http://www.antlr.org/download/antlr-runtime-%{V_antlr}.jar
Source2:      http://www.antlr.org/download/antlrworks-%{V_antlrworks}.jar
Source3:      antlr.sh
Source4:      antlrworks.sh

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130, java, JAVA-JDK
AutoReq:      no
AutoReqProv:  no

%description
    ANother Tool for Language Recognition (ANTLR, formerly PCCTS)
    is a language tool that provides a framework for constructing
    recognizers, compilers, and translators from grammatical
    descriptions containing Java, C#, Python, or C++ actions. ANTLR
    is popular because it is easy to understand, powerful, flexible,
    generates human-readable output, and comes with complete source.
    ANTLR provides excellent support for tree construction, tree
    walking, and translation.

%track
    prog antlr = {
        version   = %{V_antlr}
        url       = http://www.antlr.org/download.html
        regex     = antlr-(__VER__)\.jar
    }
    prog antlr:antrlworks = {
        version   = %{V_antlrworks}
        url       = http://www.antlr.org/download.html
        regex     = antlrworks-(__VER__)\.jar
    }

%prep
    %setup -q -T -c

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/antlr
    %{l_shtool} install -c -m 644 \
        %{SOURCE antlr-%{V_antlr}.jar} \
        %{SOURCE antlr-runtime-%{V_antlr}.jar} \
        %{SOURCE antlrworks-%{V_antlrworks}.jar} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/antlr/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE antlr.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/antlr
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE antlrworks.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/antlrworks
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

