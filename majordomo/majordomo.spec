##
##  majordomo.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2001 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2001 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2001 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         majordomo
Summary:      Mailing List Manager
URL:          http://www.greatcircle.com/majordomo/
Vendor:       Great Circle Associates
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Mail
License:      Majordomo License Agreement
Version:      1.94.5
Release:      20011122.0

#   list of sources
Source0:      http://www.greatcircle.com/majordomo/%{version}/majordomo-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 0.9-20011025.0, perl, gcc
PreReq:       OpenPKG, openpkg >= 0.9-20011025.0, perl, bash
AutoReq:      no
AutoReqProv:  no

%description
    Mailing List Manager

%prep
    %setup -q 

%build
    %{l_rpmtool} subst \
        's;^\(PERL =\).*;\1 %{l_prefix}/bin/perl;' \
        's;^\(CC =\).*;\1 %{l_prefix}/bin/gcc;' \
        's;^\(W_HOME =\).*;\1 %{l_prefix};' \
        's;^\(W_USER =\).*;\1 %{l_fsuid};' \
        's;^\(W_GROUP =\).*;\1 %{l_fsgid};' \
        's;^\(W_SHELL =\).*;\1 %{l_prefix}/bin/bash;' \
        's;^\(TMPDIR =\).*;\1 %{l_prefix}/var/majordomo/tmp;' \
        -- Makefile
    %{l_make} %{l_mflags -O} wrapper

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -p $RPM_BUILD_ROOT%{l_prefix}
    %{l_make} %{l_mflags} install MAKEFLAGS="W_HOME=$RPM_BUILD_ROOT%{l_prefix}"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

