##
##  autorespond.spec -- OpenPKG RPM Package Specification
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
%define       V_autorespond      1.0.2
%define       V_autorespond_snap 20220326

#   package information
Name:         autorespond
Summary:      Terminal Command Auto-Responder
URL:          https://github.com/rse/autorespond
Vendor:       Dr. Ralf S. Engelschall
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Terminal
License:      MIT
Version:      %{V_autorespond}
Release:      20220326

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/autorespond/autorespond-%{V_autorespond}-%{V_autorespond_snap}.tar.gz
Source1:      autorespond.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    autorespond(1) is a small utility for executing a command in an
    interactive terminal session and automatically sending a response
    input to the command in case of an interaction timeout. It is
    intended to be used in training scenarios where some interactive
    commands (like a shell) have to be executed in a scripted session
    but they should be automatically terminated (like sending "exit\n")
    in case the trainee does not manually interact with it. This
    allows the same scripting sessions to be executed in batch and
    interactively.

%track
    prog autorespond = {
        version   = %{V_autorespond}-%{V_autorespond_snap}
        url       = http://download.openpkg.org/components/versioned/autorespond/
        regex     = autorespond-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    (   cd node_modules/node-pty
        npm-node-gyp clean
        npm-node-gyp rebuild
    ) || exit $?
    cp node_modules/autorespond/autorespond.1 .
    %{l_prefix}/bin/node-openpkg squeeze -n "default:safe"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/autorespond
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE autorespond.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/autorespond
    %{l_shtool} install -c -m 644 \
        autorespond.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/autorespond/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

