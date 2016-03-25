##
##  python-net.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   package versions
%define       V_python        2.7
%define       V_pydns         2.3.6
%define       V_dnspython     1.12.0
%define       V_twisted_major 16.0
%define       V_twisted_minor 0
%define       V_celery_v      2.0.0
%define       V_celery_c      d23e2ba
%define       V_carrot_v      0.10.4
%define       V_carrot_c      308587f
%define       V_ghettoq       0.4.5
%define       V_ipy           0.83
%define       V_netaddr       0.7.18
%define       V_autobahn      0.13.0
%define       V_ipaddress     1.0.16
%define       V_idna          2.1
%define       V_wsaccel       0.6.2
%define       V_treq          15.1.0
%define       V_txaio         2.2.2

#   package information
Name:         python-net
Summary:      Python Modules for Networking
URL:          http://www.python.org/
Vendor:       Python Community
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Language
License:      GPL
Version:      %{V_python}
Release:      20160325

#   list of sources
Source0:      http://download.sourceforge.net/pydns/pydns-%{V_pydns}.tar.gz
Source1:      http://www.dnspython.org/kits/%{V_dnspython}/dnspython-%{V_dnspython}.tar.gz
Source2:      http://pypi.python.org/packages/source/T/Twisted/Twisted-%{V_twisted_major}.%{V_twisted_minor}.tar.bz2
Source3:      http://download.github.com/ask-celery-v%{V_celery_v}-0-g%{V_celery_c}.tar.gz
Source4:      http://download.github.com/ask-carrot-v%{V_carrot_v}-0-g%{V_carrot_c}.tar.gz
Source5:      http://pypi.python.org/packages/source/g/ghettoq/ghettoq-%{V_ghettoq}.tar.gz
Source6:      http://pypi.python.org/packages/source/I/IPy/IPy-%{V_ipy}.tar.gz
Source7:      http://pypi.python.org/packages/source/n/netaddr/netaddr-%{V_netaddr}.tar.gz
Source8:      http://pypi.python.org/packages/source/a/autobahn/autobahn-%{V_autobahn}.tar.gz
Source9:      http://pypi.python.org/packages/source/i/ipaddress/ipaddress-%{V_ipaddress}.tar.gz
Source10:     http://pypi.python.org/packages/source/i/idna/idna-%{V_idna}.tar.gz
Source11:     http://pypi.python.org/packages/source/w/wsaccel/wsaccel-%{V_wsaccel}.tar.gz
Source12:     http://pypi.python.org/packages/source/t/treq/treq-%{V_treq}.tar.gz
Source13:     http://pypi.python.org/packages/source/t/txaio/txaio-%{V_txaio}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, python >= %{V_python}
PreReq:       OpenPKG, openpkg >= 20160101, python >= %{V_python}
BuildPreReq:  python-setup, python-util
PreReq:       python-setup, python-util

%description
    This is a set of Python extension modules for networking.

%track
    prog python-net:pydns = {
        version   = %{V_pydns}
        url       = http://sourceforge.net/projects/pydns/files/
        regex     = pydns-(__VER__)\.tar\.gz
    }
    prog python-net:dnspython = {
        version   = %{V_dnspython}
        url       = http://www.dnspython.org/kits/
        regex     = "(__VER__)"
    }
    prog python-net:twisted = {
        version   = %{V_twisted_major}.%{V_twisted_minor}
        url       = http://twistedmatrix.com/trac/
        regex     = Twisted-(__VER__)\.tar\.bz2
    }
    prog python-net:celery = {
        version   = v%{V_celery_v}-0-g%{V_celery_c}
        url       = http://github.com/ask/celery/downloads
        regex     = <td>v(\d+\.\d+\.\d+)</td>.*?/ask/celery/commit/([0-9a-f]{7})
        transform = "s/(v\\d+\\.\\d+\\.\\d+).*?commit\\/([0-9a-f]{7})/${1}-0-g${2}/; $_"
    }
    prog python-net:carrot = {
        version   = v%{V_carrot_v}-0-g%{V_carrot_c}
        url       = http://github.com/ask/carrot/downloads
        regex     = <td>v(\d+\.\d+\.\d+)</td>.*?/ask/carrot/commit/([0-9a-f]{7})
        transform = "s/(v\\d+\\.\\d+\\.\\d+).*?commit\\/([0-9a-f]{7})/${1}-0-g${2}/; $_"
    }
    prog python-net:gettoq = {
        version   = %{V_ghettoq}
        url       = http://pypi.python.org/pypi/ghettoq
        regex     = ghettoq-(__VER__)\.tar\.gz
    }
    prog python-net:ipy = {
        version   = %{V_ipy}
        url       = http://pypi.python.org/pypi/IPy/
        regex     = IPy-(__VER__)\.tar\.gz
    }
    prog python-net:netaddr = {
        version   = %{V_netaddr}
        url       = https://pypi.python.org/pypi/netaddr
        regex     = netaddr-(__VER__)\.tar\.gz
    }
    prog python-net:autobahn = {
        version   = %{V_autobahn}
        url       = https://pypi.python.org/pypi/autobahn
        regex     = autobahn-(__VER__)\.tar\.gz
    }
    prog python-net:ipaddress = {
        version   = %{V_ipaddress}
        url       = https://pypi.python.org/pypi/ipaddress
        regex     = ipaddress-(__VER__)\.tar\.gz
    }
    prog python-net:idna = {
        version   = %{V_idna}
        url       = https://pypi.python.org/pypi/idna
        regex     = idna-(__VER__)\.tar\.gz
    }
    prog python-net:wsaccel = {
        version   = %{V_wsaccel}
        url       = https://pypi.python.org/pypi/wsaccel
        regex     = wsaccel-(__VER__)\.tar\.gz
    }
    prog python-net:treq = {
        version   = %{V_treq}
        url       = https://pypi.python.org/pypi/treq
        regex     = treq-(__VER__)\.tar\.gz
    }
    prog python-net:txaio = {
        version   = %{V_txaio}
        url       = https://pypi.python.org/pypi/txaio
        regex     = txaio-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %setup -q -T -D -a 3
    %setup -q -T -D -a 4
    %setup -q -T -D -a 5
    %setup -q -T -D -a 6
    %setup -q -T -D -a 7
    %setup -q -T -D -a 8
    %setup -q -T -D -a 9
    %setup -q -T -D -a 10
    %setup -q -T -D -a 11
    %setup -q -T -D -a 12
    %setup -q -T -D -a 13

%build

%install
    ( cd pydns-%{V_pydns}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd dnspython-%{V_dnspython}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd Twisted-%{V_twisted_major}.%{V_twisted_minor}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd ask-celery-%{V_celery_c}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd ask-carrot-%{V_carrot_c}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd ghettoq-%{V_ghettoq}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd IPy-%{V_ipy}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd netaddr-%{V_netaddr}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd autobahn-%{V_autobahn}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd ipaddress-%{V_ipaddress}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd idna-%{V_idna}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd wsaccel-%{V_wsaccel}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd treq-%{V_treq}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd txaio-%{V_txaio}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

