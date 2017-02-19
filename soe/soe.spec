##
##  soe.spec -- OpenPKG RPM Package Specification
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
Name:         soe
Summary:      Systems of Engagement (SoE) Platform
URL:          -
Vendor:       The OpenPKG Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Meta
License:      -
Version:      20170219
Release:      20170219

#   package options
%option       with_platform   no
%option       with_farm       no

#   list of sources
Source0:      soe.yaml
Source1:      soe.tmpl
Source2:      soe.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, yaml2json, yaml-cli, njx
%if "%{with_platform}" == "yes"
PreReq:       bind, consul, nomad, dkron
PreReq:       traefik, squid
PreReq:       dex
PreReq:       nats-server, redis
PreReq:       vault, cockroach, elasticsearch, minio
PreReq:       influxdb, logstash
%endif
%if "%{with_farm}" == "yes"
PreReq:       consul, nomad
%endif

%description
    This is the OpenPKG Meta Package for the Systems of Engagement (SoE)
    platform and farm.

%track

%prep
    %setup -q -T -c

%build

%install
    #   create run-time directories
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/soe \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/var/soe/tmp

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE soe.yaml} \
        %{SOURCE soe.tmpl} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/soe/

    #   install utility
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE soe.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/soe

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/soe/*'

%files -f files

%clean

