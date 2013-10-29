##
##  python-setup.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2013 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_setuptools     1.1.7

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
Release:      20131029

#   list of sources
Source0:      http://pypi.python.org/packages/source/s/setuptools/setuptools-%{V_setuptools}.tar.gz
Patch0:       python-setup.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, python >= %{V_python}
PreReq:       OpenPKG, openpkg >= 20100101, python >= %{V_python}

%description
    This packages provides the Python setup tools.

%track
    prog python-setup = {
        version   = %{V_setuptools}
        url       = http://pypi.python.org/pypi/setuptools/
        regex     = setuptools-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n setuptools-%{V_setuptools}
    %patch -p0
    mv "setuptools/script template.py" "setuptools/script-template.py"
    mv "setuptools/script template (dev).py" "setuptools/script-template-(dev).py"

%build
    %{l_prefix}/bin/python setup.py build

%install
    %{l_prefix}/bin/python setup.py install \
        --skip-build \
        --root=$RPM_BUILD_ROOT \
        --prefix=%{l_prefix}
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

