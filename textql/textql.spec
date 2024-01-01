##
##  textql.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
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
%define       V_textql_base  2.0.3
%define       V_textql_snap  20190421

#   package information
Name:         textql
Summary:      Query CSV/TSV with SQL
URL:          https://github.com/dinedal/textql
Vendor:       Paul Bergeron
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      MIT
Version:      %{V_textql_base}.%{V_textql_snap}
Release:      20190421

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/textql/textql-%{V_textql_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    TextQL allows you to easily execute SQL against structured text like
    CSV or TSV. It works by on-the-fly importing the CSV or TSV file
    into an SQLite database.

%track
    prog textql:base = {
        version   = %{V_textql_base}
        url       = https://github.com/dinedal/textql/releases
        regex     = (__VER__)\.tar\.gz
    }
    prog textql:snap = {
        version   = %{V_textql_snap}
        url       = http://download.openpkg.org/components/versioned/textql/
        regex     = textql-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n textql

%build
    #   build program
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/dinedal/textql
    go build -v -o textql.exe textql/main.go

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/dinedal/textql/textql.exe \
        $RPM_BUILD_ROOT%{l_prefix}/bin/textql

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

