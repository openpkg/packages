##
##  python-gfx.spec -- OpenPKG RPM Package Specification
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
%define       V_python        2.7
%define       V_pil           1.1.7
%define       V_pyqrcode      1.2.1

#   package information
Name:         python-gfx
Summary:      Python Modules for Graphics Manipulation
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
Source0:      http://effbot.org/media/downloads/Imaging-%{V_pil}.tar.gz
Source1:      https://files.pythonhosted.org/packages/source/P/PyQRCode/PyQRCode-%{V_pyqrcode}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, python >= %{V_python}
PreReq:       OpenPKG, openpkg >= 20160101, python >= %{V_python}
BuildPreReq:  zlib, jpeg, tiff, png
PreReq:       zlib, jpeg, tiff, png

%description
    This is a set of Python extension modules for graphics manipulation.

%track
    prog python-gfx:pil = {
        version   = %{V_pil}
        url       = http://www.pythonware.com/products/pil/
        regex     = Imaging-(__VER__)\.tar\.gz
    }
    prog python-gfx:pyqrcode = {
        version   = %{V_pyqrcode}
        url       = https://pypi.python.org/pypi/PyQRCode
        regex     = PyQRCode-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1

%build

%install
    ( cd Imaging-%{V_pil}
      %{l_shtool} subst \
          -e 's;/usr/local/lib;%{l_prefix}/lib;' \
          -e 's;/usr/local/include;%{l_prefix}/include;' \
          -e 's;/usr/lib;%{l_prefix}/lib;' \
          -e 's;/usr/include;%{l_prefix}/include;' \
          -e 's;\(FREETYPE_ROOT *=\) *None;\1 "%{l_prefix}/lib", "%{l_prefix}/include";' \
          -e 's;\(TIFF_ROOT *=\) *None;\1 "%{l_prefix}/lib", "%{l_prefix}/include/tiff";' \
          -e 's;\(JPEG_ROOT *=\) *None;\1 "%{l_prefix}/lib", "%{l_prefix}/include";' \
          -e 's;\(ZLIB_ROOT *=\) *None;\1 "%{l_prefix}/lib", "%{l_prefix}/include";' \
          setup.py
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd PyQRCode-%{V_pyqrcode}
      PYTHONPATH=$RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages \
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

