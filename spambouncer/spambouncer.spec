##
##  spambouncer.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         spambouncer
Summary:      Spam Mail Bouncer
URL:          http://www.spambouncer.org/
Vendor:       Catherine A. Hampton
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Mail
License:      GPL
Version:      2.0.20050624
Release:      20061013

#   list of sources
Source0:      ftp://ftp.openpkg.org/sources/CPY/VERSIONED/spambouncer/sb-%{version}.tar.gz
Source1:      spambouncer.rc

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130, procmail
AutoReq:      no
AutoReqProv:  no

%description
    The SpamBouncer is a set of procmail recipes, or instructions, which
    search the headers and text of your incoming email to see if it
    meets one or more conditions which indicate Spam mail.

%track
    prog spambouncer = {
        version   = %{version}
        url       = ftp://ftp.openpkg.org/sources/CPY/VERSIONED/spambouncer/
        regex     = sb-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c spambouncer-%{version}

%build
    #   remove unused files
    rm -rf auxiliary

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/spambouncer \
        $RPM_BUILD_ROOT%{l_prefix}/share/spambouncer
    cp -r * $RPM_BUILD_ROOT%{l_prefix}/share/spambouncer/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE spambouncer.rc} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/spambouncer/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

