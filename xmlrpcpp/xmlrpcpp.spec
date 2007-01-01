##
##  xmlrpcpp.spec -- OpenPKG RPM Package Specification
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
Name:         xmlrpcpp
Summary:      XML-RPC
URL:          http://sourceforge.net/projects/xmlrpcpp/
Vendor:       Chris Morley
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        RPC
License:      LGPL
Version:      0.7
Release:      20061015

#   list of sources
Source0:      http://switch.dl.sourceforge.net/xmlrpcpp/xmlrpc++%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    XmlRpc++ is an implementation of the XmlRpc protocol written in C++.
    XmlRpc++ is designed to make it easy to incorporate XmlRpc client
    and server support into C++ applications.

%track
    prog xmlrpcpp = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/xmlrpcpp/
        regex     = xmlrpc\+\+(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n xmlrpc++%{version}
    %{l_shtool} subst \
        -e 's;\(params\[0]\[params\[0]\.size\);(std::string)\1;' \
        test/Validator.cpp
    %{l_shtool} subst \
        -e 's;^\(CXX[^=a-zA-Z]*\)=.*;\1= %{l_cxx};' \
        -e 's;^\(GCCWARN.*\)-Wall -Wstrict-prototypes;\1-Wall;' \
        test/Makefile \
        Makefile
    %{l_shtool} subst \
        -e 's;^\(\$(TESTS):\).*;\1;' \
        -e 's;^\(LIB[^=]*\)=.*;\1= -lXmlRpc;' \
        -e 's;^\(SRC[^=]*\)=.*;\1= %{l_prefix}/include/xmlrpcpp;' \
        test/Makefile

%build
    %{l_make} %{l_mflags -O} libXmlRpc.a

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/include/xmlrpcpp
    %{l_shtool} install -c -m 644 \
        *.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        src/*.h $RPM_BUILD_ROOT%{l_prefix}/include/xmlrpcpp/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

