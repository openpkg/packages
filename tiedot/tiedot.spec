##
##  tiedot.spec -- OpenPKG RPM Package Specification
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

#   package information
%define       V_tiedot_base  3.3
%define       V_tiedot_snap  20171225

#   package information
Name:         tiedot
Summary:      JSON Database
URL:          https://github.com/HouzuoGuo/tiedot
Vendor:       Howard Guo
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      BSD
Version:      %{V_tiedot_base}.%{V_tiedot_snap}
Release:      20171225

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/tiedot/tiedot-%{V_tiedot_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    tiedot is a document database engine that uses JSON as document
    notation; it has a powerful query processor that supports advanced
    set operations; it can be embedded into your program, or run a
    stand-alone server using HTTP for an API.

%track
    prog tiedot:base = {
        version   = %{V_tiedot_base}
        url       = https://github.com/HouzuoGuo/tiedot/releases
        regex     = (__VER__)\.tar\.xz
    }
    prog tiedot:snap = {
        version   = %{V_tiedot_snap}
        url       = http://download.openpkg.org/components/versioned/tiedot/
        regex     = tiedot-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n tiedot

%build
    #   build program
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/HouzuoGuo/tiedot
    go build -x .

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/HouzuoGuo/tiedot/tiedot \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

