##
##  gopass.spec -- OpenPKG RPM Package Specification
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
%define       V_gopass_base 1.0.2
%define       V_gopass_snap 20170324

#   package information
Name:         gopass
Summary:      Password Manager
URL:          https://www.justwatch.com/gopass
Vendor:       JustWatch GmbH
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Filesystem
License:      MIT
Version:      %{V_gopass_base}.%{V_gopass_snap}
Release:      20170324

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/gopass/gopass-%{V_gopass_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Password management should be simple and follow Unix philosophy.
    With gopass, each secret lives inside of a gpg encrypted file whose
    filename is the title of the website or resource that requires the
    secret. These encrypted files may be organized into meaningful
    folder hierarchies, copied from computer to computer, and, in
    general, manipulated using standard command line file management
    utilities.

%track
    prog gopass:release = {
        version   = %{V_gopass_base}
        url       = https://github.com/justwatchcom/gopass/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog gopass:snapshot = {
        version   = %{V_gopass_snap}
        url       = http://download.openpkg.org/components/versioned/gopass/
        regex     = gopass-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n gopass

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/justwatchcom/gopass
    go build -x -o gopass

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/justwatchcom/gopass/gopass \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

