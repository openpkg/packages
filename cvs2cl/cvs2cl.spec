##
##  cvs2cl.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         cvs2cl
Summary:      CVS log to GNU ChangeLog conversion utility
URL:          http://www.red-bean.com/cvs2cl/
Vendor:       Karl Fogel
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        SCM
License:      GPL
Version:      2.55
Release:      20040627

#   list of sources
Source0:      http://www.red-bean.com/cvs2cl/cvs2cl.pl
Patch0:       cvs2cl.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl
PreReq:       OpenPKG, openpkg >= 20040130, perl, cvs
AutoReq:      no
AutoReqProv:  no

%description
    cvs2cl is a Perl script that does what you think it does: it produces a
    GNU-style ChangeLog for CVS- controlled sources, by running "cvs log" and
    parsing the output. Duplicate log messages get unified in the Right Way.

%track
    prog cvs2cl = {
        disabled
        comment   = "rse: author does not provide versioned distribution file"
        version   = %{version}
        url       = http://www.red-bean.com/cvs2cl/
        regex     = cvs2cl\.pl
    }

%prep
    %setup -q -c -T
    cp %{SOURCE cvs2cl.pl} .
    %patch -p0

%build
    pod2man --section=1 cvs2cl.pl >cvs2cl.1

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -m 755 \
        -e 's;#!/bin/sh;#!%{l_prefix}/bin/perl;' \
        -e 's;^exec perl;#exec perl;' \
        %{SOURCE cvs2cl.pl} $RPM_BUILD_ROOT%{l_prefix}/bin/cvs2cl
    %{l_shtool} install -c -m 644 \
        cvs2cl.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

