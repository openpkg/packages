##
##  antlr.spec -- OpenPKG RPM Package Specification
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
Name:         antlr
Summary:      ANother Tool for Language Recognition
URL:          http://www.antlr.org/
Vendor:       Terence Parr
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CompilerCompiler
License:      GPL
Version:      2.7.7
Release:      20070826

#   list of sources
Source0:      http://www.antlr.org/download/antlr-%{version}.tar.gz
Source1:      antlr.mk

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, gcc::with_cxx = yes, gcc::with_java = yes, make
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    ANTLR, ANother Tool for Language Recognition, (formerly PCCTS)
    is a language tool that provides a framework for constructing
    recognizers, compilers, and translators from grammatical
    descriptions containing Java, C#, Python, or C++ actions. ANTLR
    is popular because it is easy to understand, powerful, flexible,
    generates human-readable output, and comes with complete source.
    ANTLR provides excellent support for tree construction, tree
    walking, and translation. This packaging contains a GCJ compiled
    ANTLR executable and mainly supports C++ grammar actions.

%track
    prog antlr = {
        comment   = "thl: 3.x build process changed significantly. Needs complete overhaul"
        version   = %{version}
        url       = http://www.antlr.org/download/
        regex     = antlr-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --includedir=%{l_prefix}/include/antlr \
        --enable-cxx \
        --disable-java \
        --disable-python \
        --disable-csharp
    %{l_make} %{l_mflags}
    %{l_make} %{l_mflags} -f %{SOURCE antlr.mk}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/include/antlr \
        $RPM_BUILD_ROOT%{l_prefix}/share/antlr
    %{l_shtool} install -c -s -m 755 \
        antlr/antlr $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 755 \
        scripts/antlr-config $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        lib/cpp/src/libantlr.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        lib/cpp/antlr/* $RPM_BUILD_ROOT%{l_prefix}/include/antlr/
    %{l_shtool} install -c -m 644 \
        doc/*.html doc/*.gif doc/*.jpg \
        $RPM_BUILD_ROOT%{l_prefix}/share/antlr/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%doc %{l_prefix}/share/antlr/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

