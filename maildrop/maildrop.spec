##
##  maildrop.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         maildrop
Summary:      Mail Delivery Agent
URL:          http://www.courier-mta.org/maildrop/
Vendor:       Sam Varshavchik
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Mail
License:      GPL
Version:      2.8.3.20150809
Release:      20150810

#   list of sources
Source0:      http://vorboss.dl.sourceforge.net/courier/maildrop-%{version}.tar.bz2
Patch0:       maildrop.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20120101, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20120101
BuildPreReq:  pcre, db, libidn, libiconv, libunicode
PreReq:       pcre, db, libidn, libiconv, libunicode

%description
    Maildrop is the mail filter/mail delivery agent that's used by the
    Courier Mail Server. This is a standalone build of the maildrop mail
    filter that can be used with other mail servers. Maildrop reads a
    mail message from standard input, then delivers the message to your
    mailbox. Maildrop knows how to deliver mail to mbox-style mailboxes,
    and maildirs.

%track
    prog maildrop = {
        version   = %{version}
        url       = http://www.courier-mta.org/download.php
        regex     = maildrop-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lidn -liconv" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-etcdir=%{l_prefix}/etc/maildrop \
        --with-db=db \
        --enable-sendmail=%{l_prefix}/sbin/sendmail \
        --enable-trusted-users="%{l_rusr}" \
        --enable-tempdir=".maildrop-tmp" \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/maildrop
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

