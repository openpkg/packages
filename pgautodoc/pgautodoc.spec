##
##  pgautodoc.spec -- OpenPKG RPM Specification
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
Name:         pgautodoc
Summary:      PostgreSQL Reengineering Tool
URL:          http://www.rbt.ca/autodoc/
Vendor:       Rod Taylor
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Misc
License:      BSD
Version:      1.22
Release:      20040313

#   list of sources
Source0:      http://www.rbt.ca/autodoc/binaries/postgresql_autodoc-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130, postgresql, perl, perl-dbi
AutoReq:      no
AutoReqProv:  no

%description
    This is a utility which will run through PostgreSQL system tables
    and returns HTML, DOT, and 2 styles of XML which describes the
    database. The HTML is human readable (via webbrowser). The first
    style of XML is actually the fileformat of Dia, a UML diagram tool.
    The second type of XML is similar to the HTML but in the Docbook
    4 format. It enables you to mix in other docbook documentation
    via the XREFs, generating PDFs, HTML, RTF, or other formatted
    documents. Between these tools and JavaDoc with the appropriate
    XREFs, documentation about a project can be generated quickly and be
    easily updatable yet have a very professional look with some DSSSL
    work.

%track
    prog pgautodoc = {
        version   = %{version}
        url       = http://www.rbt.ca/autodoc/releasenotes.html
        regex     = postgresql_autodoc-(\d+.\d+)\.tar\.gz
    }

%prep
    %setup -q -n postgresql_autodoc

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -m 755 \
        -e 's;/usr/bin/perl;%{l_prefix}/bin/perl;' \
        postgresql_autodoc.pl $RPM_BUILD_ROOT%{l_prefix}/bin/pg_autodoc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

