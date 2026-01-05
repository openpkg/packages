##
##  bash-oo.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         bash-oo
Summary:      Bash Standard Framework
URL:          https://github.com/niieani/bash-oo-framework
Vendor:       Bazyli Brzóska
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Shell
License:      MIT
Version:      2.1
Release:      20180810

#   list of sources
Source0:      https://github.com/niieani/bash-oo-framework/archive/%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, bash

%description
    Bash oo (aka "Bash Infinity") is an extension package for bash(1),
    providing a standard library and a boilerplate framework for writing
    tools using bash. It's modular and lightweight, while managing to
    implement some concepts from C#, Java or JavaScript into bash. The
    Infinity Framework is also plug & play: include it at the beginning
    of your existing script to import any of the individual features
    such as error handling, and start using other features gradually.

%track
    prog bash-oo = {
        version   = %{version}
        url       = https://github.com/niieani/bash-oo-framework/releases
        regex     = (__VER__)\.tar\.gz
    }

%prep
    %setup -n bash-oo-framework-%{version}

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/bash/oo
    cp -rp lib/* \
        $RPM_BUILD_ROOT%{l_prefix}/etc/bash/oo/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

