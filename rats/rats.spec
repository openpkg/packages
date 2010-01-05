##
##  rats.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         rats
Summary:      Parser Generator for Parsing Expression Grammars (PEG)
URL:          http://www.cs.nyu.edu/rgrimm/xtc/rats.html
Vendor:       Robert Grimm
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CompilerCompiler
License:      GPL
Version:      1.14.4
Release:      20090930

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/rats/xtc-%{version}.jar
Source1:      http://download.openpkg.org/components/versioned/rats/rats-runtime-%{version}.jar
Source2:      rats.sh

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823, java, JAVA-JDK
AutoReq:      no
AutoReqProv:  no

%description
    Rats! is an easily extensible parser generator written in Java
    for C-like languages, though currently it only generates parsers
    in Java. Rats! has been explicitly designed so that grammars are
    concise and easily modifiable. Rats! organizes grammars into
    modules; builds on Parsing Expression Grammars (PEG) instead of
    context-free grammars (CFG) and integrates lexing with parsing,
    i.e., is scannerless; supports the automatic generation of abstract
    syntax trees; and provides a well-defined interface for extending
    parsers to recognize context-sensitive languages and formats.

%track
    prog rats = {
        version   = %{version}
        url       = http://www.cs.nyu.edu/rgrimm/xtc/rats.html
        regex     = current\s+distribution</strong>\s+is\s+(__VER__)
    }

%prep
    %setup -q -T -c

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/rats
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rats.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/rats
    %{l_shtool} install -c -m 644 \
        %{SOURCE0} %{SOURCE1} $RPM_BUILD_ROOT%{l_prefix}/libexec/rats/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

