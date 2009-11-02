##
##  imap2mbox.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         imap2mbox
Summary:      IMAP Folder to MBOX Mailbox Transfer
URL:          http://www.zerozone.it/Software/Linux/imap2mbox/
Vendor:       Michele Pinassi
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Mail
License:      LGPL
Version:      1.5.0
Release:      20091102

#   list of sources
Source0:      http://www.zerozone.it/Software/Linux/imap2mbox/imap2mbox-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823, python
AutoReq:      no
AutoReqProv:  no

%description
    IMAP2MBOX transfers mails from a remote IMAP folder to a local MBOX
    format mailbox.

%track
    prog imap2mbox = {
        version   = %{version}
        url       =  http://www.zerozone.it/Software/Linux/imap2mbox/
        regex     = imap2mbox-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n imap2mbox

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/imap2mbox
    %{l_shtool} install -c -m 755 \
        imap2mbox.py $RPM_BUILD_ROOT%{l_prefix}/libexec/imap2mbox/
    cp -rp \
        imap2mbox $RPM_BUILD_ROOT%{l_prefix}/libexec/imap2mbox/
    ( echo "#!/bin/sh"
      echo "PYTHONPATH=%{l_prefix}/libexec/imap2mbox:%{l_prefix}/lib/python"
      echo "export PYTHONPATH"
      echo "exec %{l_prefix}/bin/python \\"
      echo "    %{l_prefix}/libexec/imap2mbox/imap2mbox.py \\"
      echo "    \${1+\"\$@\"}"
    ) >imap2mbox.sh
    %{l_shtool} install -c -m 755 \
        imap2mbox.sh $RPM_BUILD_ROOT%{l_prefix}/bin/imap2mbox
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

