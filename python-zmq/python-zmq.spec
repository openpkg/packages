##
##  python-zmq.spec -- OpenPKG RPM Package Specification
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
%define       V_pyzmq            17.0.0b3

#   package information
Name:         python-zmq
Summary:      Python Modules for ZeroMQ
URL:          http://www.python.org/
Vendor:       Python Community
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Language
License:      GPL
Version:      %{V_python}
Release:      20171110

#   list of sources
Source0:      https://files.pythonhosted.org/packages/source/p/pyzmq/pyzmq-%{V_pyzmq}.tar.gz
Patch0:       python-zmq.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, python >= %{V_python}
PreReq:       OpenPKG, openpkg >= 20160101, python >= %{V_python}
BuildPreReq:  zmq
PreReq:       zmq

%description
    This is a set of Python extension modules for ZeroMQ.

%track
    prog python-zmq:pyzmq = {
        version   = %{V_pyzmq}
        url       = https://pypi.python.org/pypi/pyzmq
        regex     = pyzmq-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %patch -p0

%build

%install
    ( cd pyzmq-%{V_pyzmq}
      export CC=g++
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python setup.py build_ext \
          --zmq=%{l_prefix} \
          %{l_cppflags} %{l_ldflags}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

