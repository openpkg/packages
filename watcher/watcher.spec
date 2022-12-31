##
##  watcher.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg  1.0.7
%define       V_dist  20201221

#   package information
Name:         watcher
Summary:      Filesystem Watching Utility
URL:          https://github.com/radovskyb/watcher
Vendor:       Benjamin Radovsky
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Filesystem
License:      BSD
Version:      %{V_opkg}.%{V_dist}
Release:      20201221

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/watcher/watcher-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    watcher(1) is a Go utility for watching for files or directory
    changes (recursively or non-recursively) WITHOUT using filesystem
    events (and instead using a brute-force polling approach), which
    allows it to work cross platform consistently even if it causes
    extra load for the operating system. watcher(1) watches for changes
    and notifies over channels either anytime an event or an error has
    occurred.

%track
    prog watcher:release = {
        version   = %{V_opkg}
        url       = https://github.com/radovskyb/watcher/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog watcher:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/watcher/
        regex     = watcher-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n watcher

%build
    #   build program
    export GOPATH=`pwd`
    go build -v -o watcher github.com/radovskyb/watcher/cmd/watcher

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        watcher $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

