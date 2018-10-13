##
##  neo4j-uuid.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2018 OpenPKG Project <http://openpkg.org/>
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
%define       V_uuid      3.4.8.52.17
%define       V_framework 3.4.8.52

#   package information
Name:         neo4j-uuid
Summary:      Neo4J Plugin for UUIDs
URL:          https://github.com/graphaware/neo4j-uuid
Vendor:       GraphAware
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      GPL
Version:      %{V_uuid}
Release:      20181014

#   list of sources
Source0:      https://products.graphaware.com/download/uuid/graphaware-uuid-%{V_uuid}.jar
Source1:      https://products.graphaware.com/download/framework-server-community/graphaware-server-community-all-%{V_framework}.jar
Source2:      neo4j-uuid.conf

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, neo4j

%description
    GraphAware UUID is a simple Neo4J extension that transparently
    assigns a UUID to newly created nodes and relationships in the graph
    and makes sure nobody can (accidentally or intentionally) change or
    delete them.

%track
    prog neo4j-uuid:uuid = {
        version   = %{V_uuid}
        url       = https://graphaware.com/products/
        regex     = graphaware-uuid-(__VER__)\.jar
    }
    prog neo4j-uuid:framework = {
        version   = %{V_framework}
        url       = https://graphaware.com/products/
        regex     = graphaware-server-community-all-(__VER__)\.jar
    }

%prep
    %setup -q -T -c

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/neo4j-uuid \
        $RPM_BUILD_ROOT%{l_prefix}/lib/neo4j/plugins
    %{l_shtool} install -c -m 644 \
        %{SOURCE neo4j-uuid.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/share/neo4j-uuid/
    %{l_shtool} install -c -m 644 \
        %{SOURCE graphaware-uuid-%{V_uuid}.jar} \
        $RPM_BUILD_ROOT%{l_prefix}/lib/neo4j/plugins/uuid-plugin.jar
    %{l_shtool} install -c -m 644 \
        %{SOURCE graphaware-server-community-all-%{V_framework}.jar} \
        $RPM_BUILD_ROOT%{l_prefix}/lib/neo4j/plugins/uuid-framework.jar
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

%post
    if [ ".$1" = .1 ]; then
        #   add hook to PHP configuration
        neo4jconf="$RPM_INSTALL_PREFIX/etc/neo4j/neo4j.conf"
        if [ -f $neo4jconf ]; then
            cat $RPM_INSTALL_PREFIX/share/neo4j-uuid/neo4j-uuid.conf | \
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -a -i "$RPM_INSTALL_PREFIX:neo4j-uuid" -p "#" $neo4jconf
        fi
    fi

%postun
    if [ ".$1" = .0 ]; then
        #   remove hook from PHP configuration
        neo4jconf="$RPM_INSTALL_PREFIX/etc/neo4j/neo4j.conf"
        if [ -f $neo4jconf ]; then
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -r -i "$RPM_INSTALL_PREFIX:neo4j-uuid" -p "#" $neo4jconf
        fi
    fi

