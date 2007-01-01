##
##  python-crypto.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_python        2.5
%define       V_pycrypto      2.0.1
%define       V_pyopenssl     0.6

#   package information
Name:         python-crypto
Summary:      Python Modules for Cryptography
URL:          http://www.python.org/
Vendor:       Python Community
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Language
License:      GPL
Version:      %{V_python}
Release:      20061103

#   list of sources
Source0:      http://www.amk.ca/files/python/crypto/pycrypto-%{V_pycrypto}.tar.gz
Source1:      http://switch.dl.sourceforge.net/pyopenssl/pyOpenSSL-%{V_pyopenssl}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, python >= %{V_python}
PreReq:       OpenPKG, openpkg >= 20040130, python >= %{V_python}
BuildPreReq:  openssl
PreReq:       openssl
AutoReq:      no
AutoReqProv:  no

%description
    This is a set of Python extension modules for cryptography.

%track
    prog python-crypto:pycrypto = {
        version   = %{V_pycrypto}
        url       = http://www.amk.ca/python/code/crypto
        regex     = pycrypto-(__VER__)\.tar\.gz
    }
    prog python-net:pyopenssl = {
        version   = %{V_pyopenssl}
        url       = http://prdownloads.sourceforge.net/pyopenssl/
        regex     = pyOpenSSL-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1

%build

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd pycrypto-%{V_pycrypto}
      %{l_prefix}/bin/python \
          setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    ( cd pyOpenSSL-%{V_pyopenssl}
      %{l_prefix}/bin/python setup.py build_ext %{l_cppflags openssl .} %{l_ldflags}
      %{l_prefix}/bin/python setup.py build
      %{l_prefix}/bin/python setup.py install \
          --root=$RPM_BUILD_ROOT \
          --prefix=%{l_prefix}
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

