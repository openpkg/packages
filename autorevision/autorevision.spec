##
##  autorevision.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         autorevision
Summary:      Version Control Metadata Extraction
URL:          http://www.catb.org/~esr/autorevision/
Vendor:       Eric S. Raymond
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        SCM
License:      MIT-style
Version:      1.8
Release:      20140830

#   list of sources
Source0:      http://www.catb.org/~esr/autorevision/autorevision-%{version}.tgz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, asciidoc
PreReq:       OpenPKG, openpkg >= 20100101

%description
    Extracts metadata about the current revision from your repository.
    This program is meant to be used by project build systems to extract
    properties that can be used in software version strings. Repository
    types supported include git, hg, bzr, and svn. It can create files
    containing variable and macro definitions suitable for C, C++, Java,
    sh, Python, Perl, PHP, lua, Javascript, and header files suitable
    for use with preprocessing Info.plist files.

%track
    prog autorevision = {
        version   = %{version}
        url       = http://www.catb.org/~esr/autorevision/
        regex     = autorevision-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    %{l_shtool} subst \
        -e 's;#!/bin/bash;#!%{l_bash};g' \
        autorevision
    a2x -f manpage autorevision.asciidoc

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -m 755 \
        autorevision.sh $RPM_BUILD_ROOT%{l_prefix}/bin/autorevision
    %{l_shtool} install -c -m 644 \
        autorevision.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

