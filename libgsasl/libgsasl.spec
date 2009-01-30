##
##  libgsasl.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2008 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         libgsasl
Summary:      GNU SASL Library
URL:          http://josefsson.org/libgsasl/
Vendor:       Simon Josefsson
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Cryptography
License:      LGPL
Version:      0.2.29
Release:      20090130

#   package options
%option       with_kerberos  no
%option       with_ntlm      no

#   list of sources
Source0:      ftp://alpha.gnu.org/gnu/gsasl/libgsasl-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  gcrypt, libidn
PreReq:       gcrypt, libidn
%if "%{with_kerberos}" == "yes"
BuildPreReq:  KERBEROS
PreReq:       KERBEROS
%endif
%if "%{with_ntlm}" == "yes"
BuildPreReq:  libntlm
PreReq:       libntlm
%endif
AutoReq:      no
AutoReqProv:  no

%description
    GNU SASL is an implementation of the Simple Authentication and
    Security Layer framework and a few common SASL mechanisms. SASL is
    used by network servers (e.g., IMAP, SMTP) to request authentication
    from clients, and in clients to authenticate against servers.

%track
    prog libgsasl = {
        version   = %{version}
        url       = ftp://alpha.gnu.org/gnu/gsasl/
        regex     = libgsasl-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    GREP="grep" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-libgcrypt \
        --with-libgcrypt-prefix=%{l_prefix} \
        --with-stringprep \
%if "%{with_kerberos}" == "yes"
        --enable-gssapi \
        --with-libgss-prefix=%{l_prefix} \
%else
        --disable-gssapi \
        --without-libgss-prefix \
%endif
%if "%{with_ntlm}" == "yes"
        --enable-ntlm \
        --with-libntlm-prefix=%{l_prefix} \
%else
        --disable-ntlm \
        --without-libntlm-prefix \
%endif
        --disable-shared \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

