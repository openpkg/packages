##
##  pawk.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2026 OpenPKG Project <http://openpkg.org/>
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
%define       V_pawk_base 0.7.0
%define       V_pawk_snap 20190720

#   package information
Name:         pawk
Summary:      Python-Style AWK
URL:          https://github.com/alecthomas/pawk
Vendor:       Alec Thomas
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Text
License:      Open Source
Version:      %{V_pawk_base}.%{V_pawk_snap}
Release:      20190810

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/pawk/pawk-%{V_pawk_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, python, python-setup
PreReq:       OpenPKG, openpkg >= 20160101, python

%description
    PAWK aims to bring the full power of Python to AWK-like
    line-processing.

%track
    prog pawk:release = {
        version   = %{V_pawk_base}
        url       = https://github.com/alecthomas/pawk/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog pawk:snapshot = {
        version   = %{V_pawk_snap}
        url       = http://download.openpkg.org/components/versioned/pawk/
        regex     = pawk-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n pawk

%build

%install
    %{l_prefix}/bin/python \
        setup.py install \
        --root=$RPM_BUILD_ROOT \
        --prefix=%{l_prefix}
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

