##
##  python-ds.spec -- OpenPKG RPM Package Specification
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

#   package versions
%define       V_python           2.7
%define       V_pytrie           0.3
%define       V_enum34           1.1.6
%define       V_bitstring        3.1.5
%define       V_sortedcontainers 1.5.7

#   package information
Name:         python-ds
Summary:      Python Modules for Data Structures
URL:          http://www.python.org/
Vendor:       Python Community
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Language
License:      GPL
Version:      %{V_python}
Release:      20170218

#   list of sources
Source0:      https://files.pythonhosted.org/packages/source/P/PyTrie/PyTrie-%{V_pytrie}.tar.gz
Source1:      https://files.pythonhosted.org/packages/source/e/enum34/enum34-%{V_enum34}.tar.gz
Source2:      https://files.pythonhosted.org/packages/source/b/bitstring/bitstring-%{V_bitstring}.zip
Source3:      https://files.pythonhosted.org/packages/source/s/sortedcontainers/sortedcontainers-%{V_sortedcontainers}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, python >= %{V_python}, python-setup
PreReq:       OpenPKG, openpkg >= 20160101, python >= %{V_python}

%description
    This is a set of Python extension modules for data structures.

%track
    prog python-ds:pytrie = {
        version   = %{V_pytrie}
        url       = https://pypi.python.org/pypi/PyTrie
        regex     = PyTrie-(__VER__)\.tar\.gz
    }
    prog python-ds:enum34 = {
        version   = %{V_enum34}
        url       = https://pypi.python.org/pypi/enum34
        regex     = enum34-(__VER__)\.tar\.gz
    }
    prog python-ds:bitstring = {
        version   = %{V_bitstring}
        url       = https://pypi.python.org/pypi/bitstring
        regex     = bitstring-(__VER__)\.zip
    }
    prog python-ds:sortedcontainers = {
        version   = %{V_sortedcontainers}
        url       = https://pypi.python.org/pypi/sortedcontainers
        regex     = sortedcontainers-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %setup -q -T -D -a 3

%build

%install
    ( cd PyTrie-%{V_pytrie}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd enum34-%{V_enum34}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd bitstring-%{V_bitstring}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd sortedcontainers-%{V_sortedcontainers}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

