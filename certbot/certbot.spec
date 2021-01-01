##
##  certbot.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2021 OpenPKG Project <http://openpkg.org/>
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
%define       V_python 3.8
%define       V_opkg   0.40.1
%define       V_dist   0.40.1

#   package information
Name:         certbot
Summary:      Let's Encrypt Client
URL:          https://certbot.eff.org/
Vendor:       EFF
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Cryptography
License:      Apache
Version:      %{V_opkg}
Release:      20191107

#   list of sources
Source0:      https://github.com/certbot/certbot/archive/v%{V_dist}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, python
PreReq:       OpenPKG, openpkg >= 20160101, python
BuildPreReq:  python-setup, python-util, python-www, python-time, python-dialog, python-net, python-ds
PreReq:       python-setup, python-util, python-www, python-time, python-dialog, python-net, python-ds

%description
    Certbot, Let's Encrypt official client, is a fully-featured,
    extensible client for the Let's Encrypt CA (or any other CA that
    speaks the ACME protocol) that can automate the tasks of obtaining
    certificates and configuring webservers to use them.

%track
    prog certbot = {
        version   = %{V_dist}
        url       = https://github.com/certbot/certbot/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -n certbot-%{V_dist}

%build
    #   configure default paths
    %{l_shtool} subst \
        -e 's;/etc/letsencrypt;%{l_prefix}/etc/letsencrypt;g' \
        -e 's;/var/lib/letsencrypt;%{l_prefix}/var/letsencrypt/data;g' \
        -e 's;/var/log/letsencrypt;%{l_prefix}/var/letsencrypt/log;g' \
        certbot/constants.py

%install
    #   build and install ACME library
    ( cd acme
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python%{V_python}/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?

    #   build and install Let's Encrypt client
    PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python%{V_python}/site-packages \
    %{l_prefix}/bin/python setup.py install \
        --skip-build \
        --root=$RPM_BUILD_ROOT \
        --prefix=%{l_prefix}

    #   install missing parts (not installed with command above)
    cp -rp certbot \
        $RPM_BUILD_ROOT%{l_prefix}/lib/python%{V_python}/site-packages/

    #   create run-time directories
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/certbot \
        $RPM_BUILD_ROOT%{l_prefix}/var/certbot/data \
        $RPM_BUILD_ROOT%{l_prefix}/var/certbot/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/certbot/run

    #   determine installation paths
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

