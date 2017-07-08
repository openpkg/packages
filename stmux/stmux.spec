##
##  stmux.spec -- OpenPKG RPM Package Specification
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
%define       V_stmux      1.4.14
%define       V_stmux_snap 20170708

#   package information
Name:         stmux
Summary:      Simple Terminal Multiplexer
URL:          https://github.com/rse/stmux
Vendor:       Ralf S. Engelschall
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Terminal
License:      MIT
Version:      %{V_stmux}
Release:      20170708

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/stmux/stmux-%{V_stmux}-%{V_stmux_snap}.tar.gz
Source1:      stmux.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    This is a simple terminal multiplexing utility for Node.js
    environments. It is inspired by the awesome and unreachable tmux
    native Unix utility. The stmux utility is intended to provide just
    a very tiny subset of the original tmux functionality, but in a
    portable way for bare Node.js environments and with some special
    features for application build environments. Most notably, stmux
    has a built-time error detection and notification feature, can
    automatically restart terminated commands, and can automatically
    close or wait after all spawned commands have successfully or
    unsuccessfully terminated.

%track
    prog stmux = {
        version   = %{V_stmux}-%{V_stmux_snap}
        url       = http://download.openpkg.org/components/versioned/stmux/
        regex     = stmux-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    (   cd node_modules/node-pty
        npm-node-gyp clean
        npm-node-gyp rebuild
    ) || exit $?

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/stmux
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE stmux.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/stmux
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/stmux/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

