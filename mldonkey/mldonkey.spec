##
##  mldonkey.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         mldonkey
Summary:      Multi-Platform Multi-Networks Peer-to-Peer (P2P) Client/Server
URL:          http://www.nongnu.org/mldonkey/
Vendor:       The MLdonkey Team
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      MLdonkey/GPL
Version:      2.5.22
Release:      20041006

#   package options
%option       with_gui  yes

#   list of sources
Source0:      http://savannah.nongnu.org/download/mldonkey/mldonkey-%{version}.tar.gz
Source1:      mldonkey.sh
Source2:      mldonkeyrc

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  ocaml
PreReq:       ocaml
%if "%{with_gui}" == "yes"
BuildPreReq:  X11, ocaml-gtk, ocaml-gtk::with_gtk1 = yes
PreReq:       X11, ocaml-gtk, ocaml-gtk::with_gtk1 = yes
%endif
AutoReq:      no
AutoReqProv:  no

%description
    MLdonkey is a multi-platform multi-networks Peer-to-Peer (P2P)
    client. Originally, it was the first open-source client to access
    the eDonkey network. Currently, it supports several large networks,
    such as eDonkey, Overnet, Bittorrent, Gnutella, Gnutella2,
    Fasttrack, Soulseek, Direct-Connect, and OpenNap. Networks can be
    enabled/disabled, searches are performed in parallel on all enabled
    networks.

%track
    prog mldonkey = {
        version   = %{version}
        url       = http://savannah.nongnu.org/download/mldonkey/
        regex     = mldonkey-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    #   configure program
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    OCAMLC="%{l_prefix}/bin/ocamlc" \
%if "%{with_gui}" != "yes"
    GTK_CONFIG="no" \
%endif
    WGET="no" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-batch \
        --enable-multinet \
        --enable-ocamlver=3 \
%if "%{with_gui}" == "yes"
        --enable-gui
%else
        --disable-gui
%endif

    #   build main program and addons
    %{l_make} %{l_mflags -O}
    %{l_make} %{l_mflags -O} utils

%install
    #   install main program and addons
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        mlnet ed2k_hash get_range make_torrent subconv \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
%if "%{with_gui}" == "yes"
    %{l_shtool} install -c -s -m 755 \
        mlchat mlgui mlguistarter mlim mlnet+gui mlprogress \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
%endif

    #   install user wrapper script and configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/mldonkey
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE mldonkey.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/mldonkey
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE mldonkeyrc} $RPM_BUILD_ROOT%{l_prefix}/etc/mldonkey/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/mldonkey/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

