##
##  docutils.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         docutils
Summary:      Set of tools for processing plain-text docs into HTML, LaTeX, etc.
URL:          http://docutils.sourceforge.net/
Vendor:       David Goodger et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        JUNK
Group:        Text
License:      PD with exceptions
Version:      0.3.7
Release:      20050301

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/docutils/docutils-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, python
PreReq:       OpenPKG, openpkg >= 20040130, python
AutoReq:      no
AutoReqProv:  no

%description
    The purpose of the Docutils project is to create a set of tools for
    processing plaintext documentation into useful formats, such as
    HTML, XML, and LaTeX. Includes reStructuredText, the easy to read,
    easy to use, what-you-see-is-what-you-get plaintext markup language

%track
    prog docutils = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/docutils/
        regex     = docutils-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    :

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/python setup.py install \
        --root=$RPM_BUILD_ROOT
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

