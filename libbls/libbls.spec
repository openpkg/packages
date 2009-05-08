##
##  libbls.spec -- OpenPKG RPM Package Specification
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
Name:         libbls
Summary:      Efficient Data Manipulation Library
URL:          http://libbls.hellug.gr/
Vendor:       Alexandros Frantzis, Michael Iatrou
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Libraries
License:      LGPL
Version:      0.2.0
Release:      20090508

#   list of sources
Source0:      http://libbls.hellug.gr/libbls-%{version}.tar.gz
Patch0:       libbls.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, scons, gcc
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    libbls is a highly efficient, flexible and robust data manipulation
    library in the form of an editable buffer. An editable buffer
    is a data structure which stores data and allows for efficient
    insert, replace, delete, copy, multiple undo and redo editing
    operations. libbls does all these in a fast and memory efficient
    manner, combining data from both memory and arbitrary sized chunks
    from files.

%track
    prog libbls = {
        version   = %{version}
        url       = http://libbls.hellug.gr/download.html
        regex     = libbls-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    scons \
        lfs=0 \
        destdir=$RPM_BUILD_ROOT \
        prefix=%{l_prefix} \
        includedir=%{l_prefix}/include \
        lib

%install
    rm -rf $RPM_BUILD_ROOT
    scons \
        lfs=0 \
        destdir=$RPM_BUILD_ROOT \
        prefix=%{l_prefix} \
        includedir=%{l_prefix}/include \
        install-links=no \
        install
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

