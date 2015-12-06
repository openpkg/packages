##
##  python-sys.spec -- OpenPKG RPM Package Specification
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

#   package versions
%define       V_python         2.7
%define       V_psutil         2.1.1
%define       V_setproctitle   1.1.8
%define       V_cffi           1.3.1
%define       V_pycparser      2.14

#   package information
Name:         python-sys
Summary:      Python Modules for System Functionalities
URL:          http://www.python.org/
Vendor:       Python Community
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Language
License:      GPL
Version:      %{V_python}
Release:      20151206

#   list of sources
Source0:      http://pypi.python.org/packages/source/p/psutil/psutil-%{V_psutil}.tar.gz
Source1:      http://pypi.python.org/packages/source/s/setproctitle/setproctitle-%{V_setproctitle}.tar.gz
Source2:      http://pypi.python.org/packages/source/c/cffi/cffi-%{V_cffi}.tar.gz
Source3:      http://pypi.python.org/packages/source/p/pycparser/pycparser-%{V_pycparser}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, python >= %{V_python}
PreReq:       OpenPKG, openpkg >= 20140101, python >= %{V_python}

%description
    This is a set of Python extension modules for utility
    functionalities.

%track
    prog python-util:psutil = {
        version   = %{V_psutil}
        url       = https://pypi.python.org/pypi/psutil
        regex     = psutil-(__VER__)\.tar\.gz
    }
    prog python-util:setproctitle = {
        version   = %{V_setproctitle}
        url       = https://pypi.python.org/pypi/setproctitle
        regex     = setproctitle-(__VER__)\.tgz
    }
    prog python-util:cffi = {
        version   = %{V_cffi}
        url       = https://pypi.python.org/pypi/cffi
        regex     = cffi-(__VER__)\.tgz
    }
    prog python-util:pycparser = {
        version   = %{V_pycparser}
        url       = https://pypi.python.org/pypi/pycparser
        regex     = pycparser-(__VER__)\.tgz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %setup -q -T -D -a 3

%build

%install
    ( cd psutil-%{V_psutil}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd setproctitle-%{V_setproctitle}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd cffi-%{V_cffi}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd pycparser-%{V_pycparser}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

