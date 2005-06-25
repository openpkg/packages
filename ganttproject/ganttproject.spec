##
##  ganttproject.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         ganttproject
Summary:      Project Planner
URL:          http://www.ganttproject.org/
Vendor:       Alexandre Thomas
Packager:     OpenPKG
Distribution: OpenPKG
Class:        EVAL
Group:        Development
License:      GPL
Version:      1.10.3
Release:      20050625

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/ganttproject/ganttproject-%{version}-src.zip
Source1:      http://svn.weird-birds.org/wbc/gan2svg/gan2svg.xsl
Patch0:       ganttproject.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, JDK, ant, infozip
PreReq:       OpenPKG, openpkg >= 20040130, JRE
AutoReq:      no
AutoReqProv:  no

%description
    The ganttproject is a project management tool with a comfortable gui
    and several output options. A typical manager uses ganttproject for
    building project plans and tracking progress. Gantt charts can be
    saved in a variety of formats, due to a flexible theme based XSLT
    processor.

%track
    prog ganttproject = {
        comment   = "rse: 1.11.1: java.lang.Comparable cannot be inherited with different arguments..."
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/ganttproject/
        regex     = ganttproject-(__VER__)-src\.zip
    }

%prep
    rm -rf ganttproject-%{version}
    unzip -qq %{SOURCE0}
    cd ganttproject-%{version}
    %patch -p0

%build
    cd ganttproject-%{version}
    ant -Dsource=1.4 -Dnowarn=on -Ddebug=off -Doptimize=on

%install
    ( cd ganttproject-%{version}
      rm -rf $RPM_BUILD_ROOT
      %{l_shtool} mkdir -f -p -m 755 \
          $RPM_BUILD_ROOT%{l_prefix}/bin \
          $RPM_BUILD_ROOT%{l_prefix}/libexec/ganttproject
      rm data/MANIFEST*
      mv data $RPM_BUILD_ROOT%{l_prefix}/libexec/ganttproject
      mv lib $RPM_BUILD_ROOT%{l_prefix}/libexec/ganttproject
      %{l_shtool} install -c -m 644 \
          build/ganttproject*.jar $RPM_BUILD_ROOT%{l_prefix}/libexec/ganttproject/lib
      %{l_shtool} install -c -m 644 \
          %{SOURCE gan2svg.xsl} $RPM_BUILD_ROOT%{l_prefix}/libexec/ganttproject/data/resources/xslt
      echo '%{l_prefix}/bin/java -jar %{l_prefix}/libexec/ganttproject/lib/ganttproject-%{version}.jar $@' \
          >$RPM_BUILD_ROOT%{l_prefix}/bin/ganttproject
      chmod +x $RPM_BUILD_ROOT%{l_prefix}/bin/ganttproject
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

