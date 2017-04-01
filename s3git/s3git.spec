##
##  s3git.spec -- OpenPKG RPM Package Specification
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
%define       V_s3git_base  0.9.2
%define       V_s3git_snap  20170401

#   package information
Name:         s3git
Summary:      Git for Cloud Storage
URL:          http://s3git.org/
Vendor:       Frank Wessels
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        SCM
License:      Apache
Version:      %{V_s3git_base}.%{V_s3git_snap}
Release:      20170401

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/s3git/s3git-%{V_s3git_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    S3Git allows you to create distributed, decentralized and versioned
    repositories that scale infinitely to 100s of millions of files
    and PBs of storage. Huge repos can be cloned on your local SSD for
    making changes, committing and pushing back. And on top of that it
    adds deduplication due to the BLAKE2 Tree hashing.

%track
    prog s3git:base = {
        version   = %{V_s3git_base}
        url       = https://github.com/s3git/s3git/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog s3git:snap = {
        version   = %{V_s3git_snap}
        url       = http://download.openpkg.org/components/versioned/s3git/
        regex     = s3git-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n s3git

%build
    #   build program
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/s3git/s3git
    go build -x

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/s3git/s3git/s3git \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

