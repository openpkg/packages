##
##  neo4j-etl.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
Name:         neo4j-etl
Summary:      Neo4J Extension Plugins
URL:          http://neo4j.org/
Vendor:       GraphAware, Neo4J Community
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      Neo4J
Version:      1.5.0
Release:      20200316

#   list of sources
Source0:      https://github.com/neo4j-contrib/neo4j-etl/releases/download/%{version}/neo4j-etl-cli-%{version}-release.zip
Source1:      neo4j-etl.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101
PreReq:       java, JAVA-JDK

%description
    This is an Extract-Transform-Load (ETL) tool for the Neo4J graph
    database to shuffle data from an RDBMS into Neo4J.

%track
    prog neo4j-etl = {
        version   = %{version}
        url       = https://github.com/neo4j-contrib/neo4j-etl/releases
        regex     = neo4j-etl-cli-(__VER__)-release\.zip
    }

%prep
    %setup -q -n neo4j-etl-cli-%{version}

%build

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/neo4j-etl

    #   install library
    %{l_shtool} install -c -m 644 \
        lib/neo4j-etl.jar \
        $RPM_BUILD_ROOT%{l_prefix}/lib/neo4j-etl/

    #   install CLI wrapper
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE neo4j-etl.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/neo4j-etl

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

