##
##  git-flow.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_base  0.4.1
%define       V_snap  20200313

#   package information
Name:         git-flow
Summary:      Git Branching Workflow Commands
URL:          https://github.com/nvie/gitflow
Vendor:       Vincent Driessen
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        SCM
License:      MIT
Version:      %{V_base}.%{V_snap}
Release:      20200313

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/git-flow/git-flow-%{V_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, git

%description
    Git Flow is a Git extension. It adds Git commands to provide
    high-level repository operations for Vincent Driessen's branching
    model "Git Flow".

%track
    prog git-flow:base = {
        version   = %{V_base}
        url       = https://github.com/Originate/git-flow/releases
        regex     = (__VER__)\.tar\.gz
    }
    prog git-flow:snap = {
        version   = %{V_snap}
        url       = http://download.openpkg.org/components/versioned/git-flow/
        regex     = git-flow-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n git-flow

%build

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/git

    #   install program
    %{l_shtool} install -c -m 755 \
        -e 's;#!/bin/sh;#!%{l_bash};g' \
        git-flow \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/git/
    %{l_shtool} install -c -m 644 \
        git-flow-feature git-flow-hotfix git-flow-init git-flow-release git-flow-support git-flow-version \
        gitflow-common gitflow-shFlags \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/git/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

