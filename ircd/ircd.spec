##
##  ircd.spec -- OpenPKG RPM Specification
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
Name:         ircd
Summary:      Internet Relay Chat (IRC) Server
URL:          http://www.irc.org/~irc/server/
Vendor:       Jarkko Oikarinen
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        IRC
License:      BSD
Version:      2.10.3p3
Release:      20011122.0

#   list of sources
Source0:      ftp://ftp.irc.org/irc/server/irc%{version}.tgz
Source1:      rc.ircd
Source2:      ircd.conf
Patch0:       irc%{version}.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 0.9-20011025.0, zlib
PreReq:       OpenPKG, openpkg >= 0.9-20011025.0
AutoReq:      no
AutoReqProv:  no

%description
    ircd is the server (daemon) program for the Internet Relay Chat.
    The ircd is a server in that its function is to "serve" the client
    program ircII with messages and commands. All commands and user
    messages are passed directly to the ircd for processing and relaying
    to other ircd sites.

%prep
    %setup -q -n irc%{version}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} -I%{l_prefix}/include" \
    CPPFLAGS="-I%{l_prefix}/include" \
    LDFLAGS="-L%{l_prefix}/lib" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/ircd \
        --libdir=%{l_prefix}/lib/ircd \
        --localstatedir=%{l_prefix}/var/ircd \
        --with-zlib-prefix=%{l_prefix} \
        --with-zlib \
        --disable-dsm
    ( cd *-*-*
      %{l_rpmtool} subst \
          's;^#undef ZIP_LINKS;#define ZIP_LINKS;' \
          -- config.h
      %{l_make} %{l_mflags -O} server \
          ircd_dir=%{l_prefix} \
          ircd_conf_dir=%{l_prefix}/etc/ircd \
          ircd_var_dir=%{l_prefix}/var/ircd \
          ircd_log_dir=%{l_prefix}/var/ircd
    )

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd *-*-*
      %{l_make} %{l_mflags} install-server \
          prefix=$RPM_BUILD_ROOT%{l_prefix} \
          ircd_dir=$RPM_BUILD_ROOT%{l_prefix} \
          ircd_conf_dir=$RPM_BUILD_ROOT%{l_prefix}/etc/ircd \
          ircd_var_dir=$RPM_BUILD_ROOT%{l_prefix}/var/ircd \
          ircd_log_dir=$RPM_BUILD_ROOT%{l_prefix}/var/ircd
    )
    mv $RPM_BUILD_ROOT%{l_prefix}/sbin/chkconf \
       $RPM_BUILD_ROOT%{l_prefix}/sbin/ircd-chkconf
    mv $RPM_BUILD_ROOT%{l_prefix}/etc/ircd/example.conf \
       $RPM_BUILD_ROOT%{l_prefix}/etc/ircd/ircd.conf.sample
    %{l_shtool} install -c -m 644 %{SOURCE ircd.conf} \
       $RPM_BUILD_ROOT%{l_prefix}/etc/ircd/ircd.conf
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 -e "s;@l_prefix@;%{l_prefix};g" \
        %{SOURCE rc.ircd} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_shtool} install -c -m 644 /dev/null \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ircd/ircd.motd
    %{l_shtool} install -c -m 644 /dev/null \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ircd/ircd.tune
    %{l_shtool} install -c -m 644 /dev/null \
        $RPM_BUILD_ROOT%{l_prefix}/var/ircd/ircd.log
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/bin
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/irc.1
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* 2> /dev/null || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/ircd/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

