##
##  python-setup.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_python         2.7
%define       V_setuptools     21.2.1
%define       V_setuptools_git 1.1
%define       V_pip            8.1.2
%define       V_pbr            1.10.0
%define       V_cython         0.24

#   package information
Name:         python-setup
Summary:      Python Setup Tools
URL:          http://pypi.python.org/pypi/setuptools/
Vendor:       Phillip J. Eby
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      PSF/ZPL
Version:      %{V_python}
Release:      20160526

#   list of sources
Source0:      http://pypi.python.org/packages/source/s/setuptools/setuptools-%{V_setuptools}.tar.gz
Source1:      http://pypi.python.org/packages/source/p/pip/pip-%{V_pip}.tar.gz
Source2:      http://pypi.python.org/packages/source/p/pbr/pbr-%{V_pbr}.tar.gz
Source3:      http://pypi.python.org/packages/source/C/Cython/Cython-%{V_cython}.tar.gz
Source4:      http://pypi.python.org/packages/source/s/setuptools-git/setuptools-git-%{V_setuptools_git}.tar.gz
Patch0:       python-setup.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, python >= %{V_python}
PreReq:       OpenPKG, openpkg >= 20140101, python >= %{V_python}

%description
    This packages provides the Python setup tools.

%track
    prog python-setup:setuptools = {
        version   = %{V_setuptools}
        url       = http://pypi.python.org/pypi/setuptools/
        regex     = setuptools-(__VER__)\.tar\.gz
    }
    prog python-setup:pip = {
        version   = %{V_pip}
        url       = http://pypi.python.org/pypi/pip/
        regex     = pip-(__VER__)\.tar\.gz
    }
    prog python-setup:pbr = {
        version   = %{V_pbr}
        url       = http://pypi.python.org/pypi/pbr/
        regex     = pbr-(__VER__)\.tar\.gz
    }
    prog python-setup:cython = {
        version   = %{V_cython}
        url       = http://pypi.python.org/pypi/Cython/
        regex     = Cython-(__VER__)\.tar\.gz
    }
    prog python-setup:setuptools-git = {
        version   = %{V_setuptools_git}
        url       = http://pypi.python.org/pypi/setuptools-git/
        regex     = setuptools-git-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %setup -q -T -D -a 3
    %setup -q -T -D -a 4
    %patch -p0

%build
    (   cd setuptools-%{V_setuptools}
        PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
        %{l_prefix}/bin/python setup.py build
        mv "setuptools/script (dev).tmpl" "setuptools/script-dev.tmpl"
    ) || exit $?
    (   cd pip-%{V_pip}
        PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
        %{l_prefix}/bin/python setup.py build
    ) || exit $?
    (   cd pbr-%{V_pbr}
        PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
        %{l_prefix}/bin/python setup.py build
    ) || exit $?
    (   cd Cython-%{V_cython}
        PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
        %{l_prefix}/bin/python setup.py build
    ) || exit $?
    (   cd setuptools-git-%{V_setuptools_git}
        PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
        %{l_prefix}/bin/python setup.py build
    ) || exit $?

%install
    (   cd setuptools-%{V_setuptools}
        PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
        %{l_prefix}/bin/python setup.py install \
            --skip-build \
            --root=$RPM_BUILD_ROOT \
            --prefix=%{l_prefix}
    ) || exit $?
    (   cd pip-%{V_pip}
        PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
        %{l_prefix}/bin/python setup.py install \
            --skip-build \
            --root=$RPM_BUILD_ROOT \
            --prefix=%{l_prefix}
    ) || exit $?
    (   cd pbr-%{V_pbr}
        PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
        %{l_prefix}/bin/python setup.py install \
            --skip-build \
            --root=$RPM_BUILD_ROOT \
            --prefix=%{l_prefix}
    ) || exit $?
    (   cd Cython-%{V_cython}
        PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
        %{l_prefix}/bin/python setup.py install \
            --skip-build \
            --root=$RPM_BUILD_ROOT \
            --prefix=%{l_prefix}
    ) || exit $?
    (   cd setuptools-git-%{V_setuptools_git}
        PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
        %{l_prefix}/bin/python setup.py install \
            --skip-build \
            --root=$RPM_BUILD_ROOT \
            --prefix=%{l_prefix}
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

