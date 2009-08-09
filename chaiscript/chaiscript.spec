##
##  chaiscript.spec -- OpenPKG RPM Package Specification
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
Name:         chaiscript
Summary:      C++ Scripting Language
URL:          http://www.chaiscript.com/
Vendor:       Jason Turner & Jonathan Turner
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      BSD
Version:      1.2
Release:      20090809

#   list of sources
Source0:      http://chaiscript.googlecode.com/files/chaiscript-%{version}-src.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  boost
PreReq:       boost
AutoReq:      no
AutoReqProv:  no

%description
    ChaiScript is one of the first (and perhaps only) embedded scripting
    language designed from the ground up to directly target C++. Being
    a native C++ application, it has some advantages over existing
    embedded scripting languages: it uses a header-only approach, which
    makes it easy to integrate with existing projects; it maintains
    type safety between your C++ application and user scripts; and it
    supports a variety of C++ techniques including callbacks, overloaded
    functions, class methods, and STL containers.

%track
    prog chaiscript = {
        version   = %{version}
        url       = http://code.google.com/p/chaiscript/downloads/list
        regex     = chaiscript-(__VER__)-src\.tar\.bz2
    }

%prep
    %setup -q

%build
    %{l_cxx} %{l_cxxflags -O} %{l_cppflags} %{l_ldflags} \
        -Iinclude src/main.cpp -o chaiscript

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/include
    cp -r include/chaiscript \
        $RPM_BUILD_ROOT%{l_prefix}/include/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

