##
##  pdftilecut.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2026 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg  0.6
%define       V_dist  20230624

#   package information
Name:         pdftilecut
Summary:      PDF Posterization Tool
URL:          https://github.com/oxplot/pdftilecut
Vendor:       Mansour Behabadi
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Graphics
License:      BSD
Version:      %{V_opkg}.%{V_dist}
Release:      20230624

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/pdftilecut/pdftilecut-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  qpdf
PreReq:       qpdf

%description
    pdftilecut(1) lets you sub-divide a PDF page(s) into smaller pages
    so you can print them on small form printers. This operation is
    sometimes called posterizing (related to printing large posters on
    home printers) and tile cropping. It is based on QPDF.

%track
    prog pdftilecut:release = {
        version   = %{V_opkg}
        url       = https://github.com/oxplot/pdftilecut/releases
        regex     = tree/v(__VER__)
    }
    prog pdftilecut:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/pdftilecut/
        regex     = pdftilecut-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n pdftilecut

%build
    #   build program
    export GOPATH=`pwd`
    export CGO_CFLAGS="%{l_cflags -O}"
    export CGO_CPPFLAGS="%{l_cppflags}"
    export CGO_LDFLAGS="%{l_ldflags} -lssl -lcrypto"
    cd src/github.com/oxplot/pdftilecut
    go build -v

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/oxplot/pdftilecut/pdftilecut \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

