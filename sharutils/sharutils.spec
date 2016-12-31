##
##  sharutils.spec -- OpenPKG RPM Package Specification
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
Name:         sharutils
Summary:      GNU Shell Archive Utilities
URL:          http://www.gnu.org/software/sharutils/
Vendor:       Free Software Foundation
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Archiver
License:      GPL
Version:      4.15.2
Release:      20150601

#   list of sources
Source0:      http://ftp.gnu.org/gnu/sharutils/sharutils-%{version}.tar.xz
Patch0:       sharutils.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, make
PreReq:       OpenPKG, openpkg >= 20160101

%description
    GNU shar makes so-called shell archives out of many files, preparing
    them for transmission by electronic mail services. A shell archive
    is a collection of files that can be unpacked by /bin/sh. A wide
    range of features provide extensive flexibility in manufacturing
    shars and in specifying shar smartness. For example, shar may
    compress files, uuencode binary files, split long files and
    construct multi-part mailings, ensure correct unsharing order,
    and provide simplistic checksums. GNU unshar scans a set of
    mail messages looking for the start of shell archives. It will
    automatically strip off the mail headers and other introductory
    text. The archive bodies are then unpacked by a copy of the shell.
    unshar may also process files containing concatenated shell
    archives.

%track
    prog sharutils = {
        version   = %{version}
        url       = http://ftp.gnu.org/gnu/sharutils/
        regex     = sharutils-(\d+\.\d+(?:\.\d+)?)\.tar\.xz
    }

%prep
    %setup -q
    %patch -p0
    chmod a+rx install-sh

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --infodir=%{l_prefix}/info \
        --mandir=%{l_prefix}/man \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install install-man \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        infodir=$RPM_BUILD_ROOT%{l_prefix}/info \
        mandir=$RPM_BUILD_ROOT%{l_prefix}/man
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/charset.alias
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* 2>/dev/null || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

