##
##  ganttproject.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         ganttproject
Summary:      Project Planner
URL:          http://www.ganttproject.org/
Vendor:       Alexandre Thomas
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Calendar
License:      GPL
Version:      2.0.5
Release:      20071008

#   list of sources
Source0:      http://switch.dl.sourceforge.net/ganttproject/ganttproject-%{version}.zip
Source1:      http://svn.weird-birds.org/wbc/gan2svg/gan2svg.xsl
Patch0:       ganttproject.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, infozip
PreReq:       OpenPKG, openpkg >= 20040130, java
AutoReq:      no
AutoReqProv:  no

%description
    The ganttproject is a project management tool with a comfortable GUI
    and several output options. A typical manager uses ganttproject for
    building project plans and tracking progress. Gantt charts can be
    saved in a variety of formats, due to a flexible theme based XSLT
    processor.

%track
    prog ganttproject = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/ganttproject/
        regex     = ganttproject-(\d+\.\d+(\.\d+)*)\.zip
    }

%prep
    %setup -c -T
    ( cd .. && unzip -q %{SOURCE0} ) || exit $?
    %patch -p0

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ganttproject \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/ganttproject
    cp -rp eclipsito.jar plugins \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/ganttproject/
    find $RPM_BUILD_ROOT%{l_prefix}/libexec/ganttproject/ -type d -print0 | xargs -0 chmod 755
    find $RPM_BUILD_ROOT%{l_prefix}/libexec/ganttproject/ -type f -print0 | xargs -0 chmod 644
    touch $RPM_BUILD_ROOT%{l_prefix}/etc/ganttproject/ganttproject-eclipsito-config.xml
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        -e 's;/bin/bash;%{l_bash};' \
        ganttproject.sh \
        $RPM_BUILD_ROOT%{l_prefix}/bin/ganttproject
    %{l_shtool} install -c -m 644 \
        %{SOURCE gan2svg.xsl} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/ganttproject/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/ganttproject/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

