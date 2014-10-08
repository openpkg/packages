##
##  protobuf-go.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2014 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         protobuf-go
Summary:      Protocol Buffers for Go
URL:          https://code.google.com/p/goprotobuf/
Vendor:       Go Community
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Network
License:      BSD
Version:      20140823
Release:      20141008

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/goprotobuf/goprotobuf-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20120101, go
PreReq:       OpenPKG, openpkg >= 20120101

%description
    This package provides Go support, in the form of a library and
    protocol compiler plugin, for Google's protocol buffers.

%track
    prog protobuf-go = {
        version   = %{version}
        url       = http://download.openpkg.org/components/versioned/goprotobuf/
        regex     = goprotobuf-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n goprotobuf

%build
    #   prepare Go build environment
    mkdir -p gopath/src/code.google.com/p/goprotobuf
    ln -s ../../../../../proto gopath/src/code.google.com/p/goprotobuf/proto
    ln -s ../../../../../protoc-gen-go gopath/src/code.google.com/p/goprotobuf/protoc-gen-go
    export GOBIN=`pwd`/bin
    export GOPATH=`pwd`/gopath

    #   build program
    (cd proto && go build -v -x) || exit $?
    (cd protoc-gen-go && go build -v -x) || exit $?

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        protoc-gen-go/protoc-gen-go $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

