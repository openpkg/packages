##
##  apache-fastcgi.spec -- OpenPKG RPM Package Specification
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
%define       V_mod_fastcgi  2.4.6
%define       V_mod_fcgid    2.2

#   package information
Name:         apache-fastcgi
Summary:      Apache Extension: FastCGI Support
URL:          http://www.fastcgi.com/
Vendor:       Open Market, Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Open Source, GPL
Version:      %{V_mod_fastcgi}
Release:      20071216

#   list of sources
Source0:      http://www.fastcgi.com/dist/mod_fastcgi-%{V_mod_fastcgi}.tar.gz
Source1:      http://switch.dl.sourceforge.net/mod-fcgid/mod_fcgid.%{V_mod_fcgid}.tar.gz
Source2:      apache-fastcgi.conf

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, apache, make
PreReq:       OpenPKG, openpkg >= 20060823, apache
AutoReq:      no
AutoReqProv:  no

%description
    This is the FastCGI extension module for the Apache HTTP webserver.

%track
    prog apache-fastcgi:mod_fastcgi = {
        version   = %{V_mod_fastcgi}
        url       = http://www.fastcgi.com/dist/
        regex     = mod_fastcgi-(__VER__)\.tar\.gz
    }
    prog apache-fastcgi:mod_fcgid = {
        version   = %{V_mod_fcgid}
        url       = http://fastcgi.coremail.cn/download.htm
        regex     = mod_fcgid\.(__VER__)\.tar.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1

%build
    #   build module
    ( cd mod_fastcgi-%{V_mod_fastcgi}
      cp Makefile.AP2 Makefile
      %{l_make} %{l_mflags} \
          top_dir=%{l_prefix}/share/apache
    ) || exit $?
    ( cd mod_fcgid.%{V_mod_fcgid}
      %{l_make} %{l_mflags} \
          top_dir=%{l_prefix}/share/apache
    ) || exit $?

%install
    #   install module
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/apache
    ( cd mod_fastcgi-%{V_mod_fastcgi}
      %{l_shtool} install -c -m 755 \
          .libs/mod_fastcgi.so $RPM_BUILD_ROOT%{l_prefix}/libexec/apache/
    ) || exit $?
    ( cd mod_fcgid.%{V_mod_fcgid}
      %{l_shtool} install -c -m 755 \
          .libs/mod_fcgid.so $RPM_BUILD_ROOT%{l_prefix}/libexec/apache/
    ) || exit $?
    %{l_shtool} install -c -m 755 \
        %{SOURCE apache-fastcgi.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/apache/apache.d/apache-fastcgi.conf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} apache status 2>/dev/null`
    [ ".$apache_active" = .yes ] && %{l_rc} apache restart
    exit 0

