##
##  go-bindata.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg  3.0.7
%define       V_dist  20170101

#   package information
Name:         go-bindata
Summary:      Asset Embedding for Go
URL:          https://github.com/jteeuwen/go-bindata
Vendor:       Jim Teeuwen
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Building
License:      CC0
Version:      %{V_opkg}
Release:      20170101

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/go-bindata/go-bindata-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    This package converts any file into managable Go source code.
    Useful for embedding binary data into a go program. The file data
    is optionally gzip compressed before being converted to a raw byte
    slice.

%track
    prog go-bindata = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/go-bindata/
        regex     = go-bindata-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n go-bindata

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/jteeuwen/go-bindata/go-bindata
    go build -x -o go-bindata *.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/jteeuwen/go-bindata/go-bindata/go-bindata \
        $RPM_BUILD_ROOT%{l_prefix}/bin/go-bindata

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

