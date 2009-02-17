##
##  bdec.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2008 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         bdec
Summary:      Generator for Binary Decoding
URL:          http://www.hl.id.au/projects/bdec/
Vendor:       Henry Ludemann
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CompilerCompiler
License:      LGPL
Version:      0.5.1
Release:      20090217

#   list of sources
Source0:      http://www.hl.id.au/projects/bdec/files/bdec-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, python
PreReq:       OpenPKG, openpkg >= 20060823, python
AutoReq:      no
AutoReqProv:  no

%description
    bdec is a set of tools for decoding binary files given an XML
    specification. It allows specifications to be easily written,
    updated, and maintained. It can decode binary files directly from
    the specification. It can generate portable, readable, and efficient
    C decoders. It provides rudimentary encoding support.

%track
    prog bdec = {
        version   = %{version}
        url       = http://www.hl.id.au/projects/bdec/
        regex     = bdec-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    %{l_prefix}/bin/python setup.py build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/python setup.py install \
        --skip-build --root=$RPM_BUILD_ROOT --prefix=%{l_prefix}
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages/tools/release* || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages/tools/test* || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

