##
##  crm114.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_dist 20070301
%define       V_opkg 20070301
%define       V_name BlameBaltar

#   package information
Name:         crm114
Summary:      CRM114 Discriminator
URL:          http://crm114.sourceforge.net/
Vendor:       William S. Yerazunis
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Mail
License:      GPL
Version:      %{V_opkg}
Release:      20070422

#   list of sources
Source0:      http://crm114.sourceforge.net/tarballs/crm114-%{V_dist}-%{V_name}.no-TRE.src.tar.gz
Patch0:       crm114.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  tre, libutf8
PreReq:       tre, libutf8
AutoReq:      no
AutoReqProv:  no

%description
    CRM114 is a system to examine incoming e-mail, system log streams,
    data files or other data streams, and to sort, filter, or alter
    the incoming files or data streams according to whatever the user
    desires. Criteria for categorization of data can be by satisfaction
    of regexes, by sparse binary polynomial matching with a Bayesian
    Chain Rule evaluator, or by other means. Accuracy of the SBPH/BCR
    classifier has been seen in excess of 99 per cent, for 1/4 megabyte
    of learning text. In other words, CRM114 learns, and it learns fast.

%track
    prog crm114 = {
        version   = %{V_dist}-%{V_name}
        url       = http://crm114.sourceforge.net/wiki/doku.php?id=download
        regex     = crm114-(__VER__([-\.][^.]+)?)\.no-TRE\.src\.tar\.gz
    }

%prep
    %setup -q -n crm114-%{V_dist}-%{V_name}.no-TRE.src
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;-ltre;%{l_ldflags} -ltre -lutf8;' \
        -e 's;-static;;' \
        Makefile
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" CFLAGS="%{l_cflags -O} -I. %{l_cppflags}" LIBS="-lm"
    cat INTRO.txt QUICKREF.txt FAQ.txt >crm114.1

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -p -f -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/cat1
    %{l_shtool} install -c -s -m 755 \
        crm114 $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        crm114.1 $RPM_BUILD_ROOT%{l_prefix}/man/cat1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

