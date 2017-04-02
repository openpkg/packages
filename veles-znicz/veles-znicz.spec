##
##  veles-znicz.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_veles_znicz       0.10.0
%define       V_veles_znicz_snap  20170402

#   package information
Name:         veles-znicz
Summary:      Machine Learning Toolkit (Neuronal Network Plugin)
URL:          https://velesnet.ml/
Vendor:       Samsung
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Algorithm
License:      Apache
Version:      %{V_veles_znicz}
Release:      20170402

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/veles/veles.znicz-%{V_veles_znicz_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, python-setup
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  python, veles
PreReq:       python, veles

%description
    Veles is Samsung's distributed platform for rapid Deep Learning
    application development. This is the Neuronal Network plugin for
    Veles.

%track
    prog veles-znicz = {
        version   = %{V_veles_znicz}
        url       = https://github.com/samsung/veles/releases
        regex     = (__VER__)\.tar\.gz
    }

%prep
    %setup -q -n veles.znicz

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages/veles/znicz
    cp -rp * \
        $RPM_BUILD_ROOT%{l_prefix}/lib/python/site-packages/veles/znicz/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

