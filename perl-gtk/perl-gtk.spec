##
##  perl-gtk.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
%define       V_gtk_perl           0.7009
%define       V_extutils_depends   0.104
%define       V_extutils_pkgconfig 1.02
%define       V_glib               1.030
%define       V_gtk2               1.030

#   package information
Name:         perl-gtk
Summary:      Perl Modules for use with the Gtk GUI
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Language
License:      GPL/Artistic
Version:      20040118
Release:      20040118

#   package options
%option       with_gtk1          yes
%option       with_gtk2          yes

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/Gtk/Gtk-Perl-%{V_gtk_perl}.tar.gz
Source1:      http://osdn.dl.sourceforge.net/gtk2-perl/ExtUtils-Depends-%{V_extutils_depends}.tar.gz
Source2:      http://osdn.dl.sourceforge.net/gtk2-perl/ExtUtils-PkgConfig-%{V_extutils_pkgconfig}.tar.gz
Source3:      http://osdn.dl.sourceforge.net/gtk2-perl/Glib-%{V_glib}.tar.gz
Source4:      http://osdn.dl.sourceforge.net/gtk2-perl/Gtk2-%{V_gtk2}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, perl, perl-openpkg
PreReq:       OpenPKG, openpkg >= 20020206, perl, perl-openpkg
%if "%{with_gtk1}" == "yes"
BuildPreReq:  gtk, perl-xml
PreReq:       gtk, perl-xml
%endif
%if "%{with_gtk2}" == "yes"
BuildPreReq:  perl-xml >= 20030920, glib2::with_threads = no, gtk2, pango, atk
PreReq:       perl-xml >= 20030920, glib2::with_threads = no, gtk2, pango, atk
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Perl modules for use with Gtk GUI:
%if "%{with_gtk1}" == "yes"
    - Gtk-Perl (%{V_gtk_perl}) [for GLib/Gtk+ 1.x]
%endif
%if "%{with_gtk2}" == "yes"
    - ExtUtils::Depends (%{V_extutils_depends}) [for GLib/Gtk+ 2.x]
    - ExtUtils::PkgConfig (%{V_extutils_pkgconfig}) [for GLib/Gtk+ 2.x]
    - Glib (%{V_glib}) [for GLib/Gtk+ 2.x]
    - Gtk2 (%{V_gtk2}) [for GLib/Gtk+ 2.x]
%endif

%prep
    %setup0 -q -c
    %setup1 -q -T -D -a 1
    %setup2 -q -T -D -a 2
    %setup3 -q -T -D -a 3
    %setup4 -q -T -D -a 4

%build

%install
    #   perform common prolog operations
    %{l_prefix}/bin/perl-openpkg prolog

    #   build and install individual modules
%if "%{with_gtk1}" == "yes"
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE0} --without-guessing
%endif
%if "%{with_gtk2}" == "yes"
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE1}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE2}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE3}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE4}
%endif

    #   perform common epilog operations
    %{l_prefix}/bin/perl-openpkg epilog

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

