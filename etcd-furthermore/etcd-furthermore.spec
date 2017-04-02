##
##  etcd-furthermore.spec -- OpenPKG RPM Package Specification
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
%define       V_furthermore      0.4.3
%define       V_furthermore_snap 20170402

#   package information
Name:         etcd-furthermore
Summary:      EtcD Command-Line Client
URL:          https://github.com/ceejbot/furthermore
Vendor:       C. J. Silverio
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Networking
License:      MIT
Version:      %{V_furthermore}
Release:      20170402

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/etcd-furthermore/furthermore-%{V_furthermore}-%{V_furthermore_snap}.tar.gz
Source1:      etcd-furthermore.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    furthermore(1) is a command-line tool that manipulates keys in an
    EtcD server or cluster somewhere over there. It's meant to be more
    convenient than etcdctl(1).

%track
    prog etcd-furthermore = {
        version   = %{V_furthermore}
        url       = https://github.com/ceejbot/furthermore/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    %{l_prefix}/bin/node-openpkg squeeze

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/etcd-furthermore
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE etcd-furthermore.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/etcd-furthermore
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/etcd-furthermore/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

