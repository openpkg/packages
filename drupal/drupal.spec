##
##  drupal.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_drupal_major               4.6
%define       V_drupal                     4.6.6
%define       V_module_adminblock          4.6.0
%define       V_module_adsense             4.6.0
%define       V_module_article             4.6.0
%define       V_module_attachment          4.6.0
%define       V_module_banner              4.6.0
%define       V_module_blogtheme           4.6.0
%define       V_module_bookmarks           4.6.0
%define       V_module_buddylist           4.6.0
%define       V_module_codefilter          4.6.0
%define       V_module_commentcloser       4.6.0
%define       V_module_customerror         4.6.0
%define       V_module_contextlinks        4.6.0
%define       V_module_daily               4.6.0
%define       V_module_diff                4.6.0
%define       V_module_event               4.6.0
%define       V_module_excerpt             4.6.0
%define       V_module_feedback            4.6.0
%define       V_module_filemanager         4.6.0
%define       V_module_filestore2          4.6.0
%define       V_module_flexinode           4.6.0
%define       V_module_forms               4.6.0
%define       V_module_form_mail           4.6.0
%define       V_module_front               4.6.0
%define       V_module_fscache             4.6.0
%define       V_module_freelinking         4.6.0
%define       V_module_glossary            4.6.0
%define       V_module_hof                 4.6.0
%define       V_module_helpedit            4.6.0
%define       V_module_highlight           4.6.0
%define       V_module_htmlarea            4.6.0
%define       V_module_image               4.6.0
%define       V_module_indexpage           4.6.0
%define       V_module_interwiki           4.6.0
%define       V_module_jsdomenu            4.6.0
%define       V_module_legal               4.6.0
%define       V_module_livediscussions     4.6.0
%define       V_module_mail                4.6.0
%define       V_module_mailalias           4.6.0
%define       V_module_mailhandler         4.6.0
%define       V_module_members             4.6.0
%define       V_module_menu_otf            4.6.0
%define       V_module_nodewords           4.6.0
%define       V_module_nmoderation         4.6.0
%define       V_module_nodevote            4.6.0
%define       V_module_node_import         4.6.0
%define       V_module_notify              4.6.0
%define       V_module_og                  4.6.0
%define       V_module_paypal_framework    4.6.0
%define       V_module_paypal_subscription 4.6.0
%define       V_module_print               4.6.0
%define       V_module_project             4.6.0
%define       V_module_quotes              4.6.0
%define       V_module_rsvp                4.6.0
%define       V_module_scheduler           4.6.0
%define       V_module_securesite          4.6.0
%define       V_module_series              4.6.0
%define       V_module_shoutbox            4.6.0
%define       V_module_sidecontent         4.6.0
%define       V_module_simplenews          4.6.0
%define       V_module_sitemap             4.6.0
%define       V_module_sitemenu            4.6.0
%define       V_module_smartypants         4.6.0
%define       V_module_smileys             4.6.0
%define       V_module_spam                4.6.0
%define       V_module_subscriptions       4.6.0
%define       V_module_summary             4.6.0
%define       V_module_survey              4.6.0
%define       V_module_syndication         4.6.0
%define       V_module_taxonomy_block      4.6.0
%define       V_module_taxonomy_browser    4.6.0
%define       V_module_taxonomy_context    4.6.0
%define       V_module_taxonomy_dhtml      4.6.0
%define       V_module_taxonomy_xml        4.6.0
%define       V_module_taxonomy_menu       4.6.0
%define       V_module_taxonomy_multi_edit 4.6.0
%define       V_module_taxonomy_theme      4.6.0
%define       V_module_textile             4.6.0
%define       V_module_theme_editor        4.6.0
%define       V_module_tinymce             4.6.0
%define       V_module_trackback           4.6.0
%define       V_module_troll               4.6.0
%define       V_module_urlfilter           4.6.0
%define       V_module_variable            4.6.0
%define       V_module_vimcolor            4.6.0
%define       V_module_webform             4.6.0
%define       V_module_weblink             4.6.0
%define       V_module_webserver_auth      4.6.0
%define       V_module_week                4.6.0
%define       V_module_wiki                4.6.0
%define       V_module_wordfilter          4.6.0
%define       V_module_workspace           4.6.0
%define       V_engine_phptemplate         4.6.0
%define       V_theme_spreadfirefox        4.6.0
%define       V_theme_democratica          4.6.0
%define       V_theme_friendselectric      4.6.0
%define       V_theme_kubrick              4.6.0

#   package information
Name:         drupal
Summary:      Content Management Platform
URL:          http://www.drupal.org/
Vendor:       Dries Buytaert et al.
Packager:     OpenPKG
Distribution: OpenPKG
Class:        PLUS
Group:        Web
License:      GPL
Version:      %{V_drupal}
Release:      20060614

#   list of sources
Source0:      http://drupal.org/files/projects/drupal-%{V_drupal}.tar.gz
Source1:      http://drupal.org/files/projects/adminblock-%{V_module_adminblock}.tar.gz
Source2:      http://drupal.org/files/projects/adsense-%{V_module_adsense}.tar.gz
Source3:      http://drupal.org/files/projects/article-%{V_module_article}.tar.gz
Source4:      http://drupal.org/files/projects/attachment-%{V_module_attachment}.tar.gz
Source5:      http://drupal.org/files/projects/banner-%{V_module_banner}.tar.gz
Source6:      http://drupal.org/files/projects/blogtheme-%{V_module_blogtheme}.tar.gz
Source7:      http://drupal.org/files/projects/bookmarks-%{V_module_bookmarks}.tar.gz
Source8:      http://drupal.org/files/projects/buddylist-%{V_module_buddylist}.tar.gz
Source9:      http://drupal.org/files/projects/codefilter-%{V_module_codefilter}.tar.gz
Source10:     http://drupal.org/files/projects/commentcloser-%{V_module_commentcloser}.tar.gz
Source11:     http://drupal.org/files/projects/customerror-%{V_module_customerror}.tar.gz
Source12:     http://drupal.org/files/projects/contextlinks-%{V_module_contextlinks}.tar.gz
Source13:     http://drupal.org/files/projects/daily-%{V_module_daily}.tar.gz
Source14:     http://drupal.org/files/projects/diff-%{V_module_diff}.tar.gz
Source15:     http://drupal.org/files/projects/event-%{V_module_event}.tar.gz
Source16:     http://drupal.org/files/projects/excerpt-%{V_module_excerpt}.tar.gz
Source17:     http://drupal.org/files/projects/feedback-%{V_module_feedback}.tar.gz
Source18:     http://drupal.org/files/projects/filemanager-%{V_module_filemanager}.tar.gz
Source19:     http://drupal.org/files/projects/filestore2-%{V_module_filestore2}.tar.gz
Source20:     http://drupal.org/files/projects/flexinode-%{V_module_flexinode}.tar.gz
Source21:     http://drupal.org/files/projects/forms-%{V_module_forms}.tar.gz
Source22:     http://drupal.org/files/projects/form_mail-%{V_module_form_mail}.tar.gz
Source23:     http://drupal.org/files/projects/front-%{V_module_front}.tar.gz
Source24:     http://drupal.org/files/projects/fscache-%{V_module_fscache}.tar.gz
Source25:     http://drupal.org/files/projects/freelinking-%{V_module_freelinking}.tar.gz
Source26:     http://drupal.org/files/projects/glossary-%{V_module_glossary}.tar.gz
Source27:     http://drupal.org/files/projects/hof-%{V_module_hof}.tar.gz
Source28:     http://drupal.org/files/projects/helpedit-%{V_module_helpedit}.tar.gz
Source29:     http://drupal.org/files/projects/highlight-%{V_module_highlight}.tar.gz
Source30:     http://drupal.org/files/projects/htmlarea-%{V_module_htmlarea}.tar.gz
Source31:     http://drupal.org/files/projects/image-%{V_module_image}.tar.gz
Source32:     http://drupal.org/files/projects/indexpage-%{V_module_indexpage}.tar.gz
Source33:     http://drupal.org/files/projects/interwiki-%{V_module_interwiki}.tar.gz
Source34:     http://drupal.org/files/projects/jsdomenu-%{V_module_jsdomenu}.tar.gz
Source35:     http://drupal.org/files/projects/legal-%{V_module_legal}.tar.gz
Source36:     http://drupal.org/files/projects/livediscussions-%{V_module_livediscussions}.tar.gz
Source37:     http://drupal.org/files/projects/mail-%{V_module_mail}.tar.gz
Source38:     http://drupal.org/files/projects/mailalias-%{V_module_mailalias}.tar.gz
Source39:     http://drupal.org/files/projects/mailhandler-%{V_module_mailhandler}.tar.gz
Source40:     http://drupal.org/files/projects/members-%{V_module_members}.tar.gz
Source41:     http://drupal.org/files/projects/menu_otf-%{V_module_menu_otf}.tar.gz
Source42:     http://drupal.org/files/projects/nodewords-%{V_module_nodewords}.tar.gz
Source43:     http://drupal.org/files/projects/nmoderation-%{V_module_nmoderation}.tar.gz
Source44:     http://drupal.org/files/projects/nodevote-%{V_module_nodevote}.tar.gz
Source45:     http://drupal.org/files/projects/node_import-%{V_module_node_import}.tar.gz
Source46:     http://drupal.org/files/projects/notify-%{V_module_notify}.tar.gz
Source47:     http://drupal.org/files/projects/og-%{V_module_og}.tar.gz
Source48:     http://drupal.org/files/projects/paypal_framework-%{V_module_paypal_framework}.tar.gz
Source49:     http://drupal.org/files/projects/paypal_subscription-%{V_module_paypal_subscription}.tar.gz
Source50:     http://drupal.org/files/projects/print-%{V_module_print}.tar.gz
Source51:     http://drupal.org/files/projects/project-%{V_module_project}.tar.gz
Source52:     http://drupal.org/files/projects/quotes-%{V_module_quotes}.tar.gz
Source53:     http://drupal.org/files/projects/rsvp-%{V_module_rsvp}.tar.gz
Source54:     http://drupal.org/files/projects/scheduler-%{V_module_scheduler}.tar.gz
Source55:     http://drupal.org/files/projects/securesite-%{V_module_securesite}.tar.gz
Source56:     http://drupal.org/files/projects/series-%{V_module_series}.tar.gz
Source57:     http://drupal.org/files/projects/shoutbox-%{V_module_shoutbox}.tar.gz
Source58:     http://drupal.org/files/projects/sidecontent-%{V_module_sidecontent}.tar.gz
Source59:     http://drupal.org/files/projects/simplenews-%{V_module_simplenews}.tar.gz
Source60:     http://drupal.org/files/projects/site_map-%{V_module_sitemap}.tar.gz
Source61:     http://drupal.org/files/projects/sitemenu-%{V_module_sitemenu}.tar.gz
Source62:     http://drupal.org/files/projects/smartypants-%{V_module_smartypants}.tar.gz
Source63:     http://drupal.org/files/projects/smileys-%{V_module_smileys}.tar.gz
Source64:     http://drupal.org/files/projects/spam-%{V_module_spam}.tar.gz
Source65:     http://drupal.org/files/projects/subscriptions-%{V_module_subscriptions}.tar.gz
Source66:     http://drupal.org/files/projects/summary-%{V_module_summary}.tar.gz
Source67:     http://drupal.org/files/projects/survey-%{V_module_survey}.tar.gz
Source68:     http://drupal.org/files/projects/syndication-%{V_module_syndication}.tar.gz
Source69:     http://drupal.org/files/projects/taxonomy_block-%{V_module_taxonomy_block}.tar.gz
Source70:     http://drupal.org/files/projects/taxonomy_browser-%{V_module_taxonomy_browser}.tar.gz
Source71:     http://drupal.org/files/projects/taxonomy_context-%{V_module_taxonomy_context}.tar.gz
Source72:     http://drupal.org/files/projects/taxonomy_dhtml-%{V_module_taxonomy_dhtml}.tar.gz
Source73:     http://drupal.org/files/projects/taxonomy_xml-%{V_module_taxonomy_xml}.tar.gz
Source74:     http://drupal.org/files/projects/taxonomy_menu-%{V_module_taxonomy_menu}.tar.gz
Source75:     http://drupal.org/files/projects/taxonomy_multi_edit-%{V_module_taxonomy_multi_edit}.tar.gz
Source76:     http://drupal.org/files/projects/taxonomy_theme-%{V_module_taxonomy_theme}.tar.gz
Source77:     http://drupal.org/files/projects/textile-%{V_module_textile}.tar.gz
Source78:     http://drupal.org/files/projects/theme_editor-%{V_module_theme_editor}.tar.gz
Source79:     http://drupal.org/files/projects/tinymce-%{V_module_tinymce}.tar.gz
Source80:     http://drupal.org/files/projects/trackback-%{V_module_trackback}.tar.gz
Source81:     http://drupal.org/files/projects/troll-%{V_module_troll}.tar.gz
Source82:     http://drupal.org/files/projects/urlfilter-%{V_module_urlfilter}.tar.gz
Source83:     http://drupal.org/files/projects/variable-%{V_module_variable}.tar.gz
Source84:     http://drupal.org/files/projects/vimcolor-%{V_module_vimcolor}.tar.gz
Source85:     http://drupal.org/files/projects/webform-%{V_module_webform}.tar.gz
Source86:     http://drupal.org/files/projects/weblink-%{V_module_weblink}.tar.gz
Source87:     http://drupal.org/files/projects/webserver_auth-%{V_module_webserver_auth}.tar.gz
Source88:     http://drupal.org/files/projects/week-%{V_module_week}.tar.gz
Source89:     http://drupal.org/files/projects/wiki-%{V_module_wiki}.tar.gz
Source90:     http://drupal.org/files/projects/wordfilter-%{V_module_wordfilter}.tar.gz
Source91:     http://drupal.org/files/projects/workspace-%{V_module_workspace}.tar.gz
Source92:     http://drupal.org/files/projects/phptemplate-%{V_engine_phptemplate}.tar.gz
Source93:     http://drupal.org/files/projects/spreadfirefox-%{V_theme_spreadfirefox}.tar.gz
Source94:     http://drupal.org/files/projects/democratica-%{V_theme_democratica}.tar.gz
Source95:     http://drupal.org/files/projects/friendselectric-%{V_theme_friendselectric}.tar.gz
Source96:     http://drupal.org/files/projects/kubrick-%{V_theme_kubrick}.tar.gz
Source100:    drupal-setup.sh
Source101:    drupal-cron.sh
Source102:    drupal-apache.conf
Source103:    rc.drupal

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
PreReq:       apache
PreReq:       apache::with_mod_php = yes
PreReq:       apache::with_mod_php_mysql = yes
PreReq:       apache::with_mod_php_xml = yes
AutoReq:      no
AutoReqProv:  no

%description
    Drupal is a dynamic web site platform which allows an individual
    or community of users to publish, manage and organize a
    variety of content, Drupal integrates many popular features of
    content management systems, weblogs, collaborative tools and
    discussion-based community software into one easy-to-use package.

%track
    prog drupal = {
        version   = %{V_drupal}
        url       = http://drupal.org/project/Drupal+project
        regex     = drupal-(__VER__)\.tar\.gz
    }
    prog drupal:adminblock = {
        disabled
        version   = %{V_module_adminblock}
        url       = http://drupal.org/project/Modules
        regex     = adminblock-(__VER__)\.tar\.gz
    }
    prog drupal:adsense = {
        disabled
        version   = %{V_module_adsense}
        url       = http://drupal.org/project/Modules
        regex     = adsense-(__VER__)\.tar\.gz
    }
    prog drupal:article = {
        disabled
        version   = %{V_module_article}
        url       = http://drupal.org/project/Modules
        regex     = article-(__VER__)\.tar\.gz
    }
    prog drupal:attachment = {
        disabled
        version   = %{V_module_attachment}
        url       = http://drupal.org/project/Modules
        regex     = attachment-(__VER__)\.tar\.gz
    }
    prog drupal:banner = {
        disabled
        version   = %{V_module_banner}
        url       = http://drupal.org/project/Modules
        regex     = banner-(__VER__)\.tar\.gz
    }
    prog drupal:blogtheme = {
        disabled
        version   = %{V_module_blogtheme}
        url       = http://drupal.org/project/Modules
        regex     = blogtheme-(__VER__)\.tar\.gz
    }
    prog drupal:bookmarks = {
        disabled
        version   = %{V_module_bookmarks}
        url       = http://drupal.org/project/Modules
        regex     = bookmarks-(__VER__)\.tar\.gz
    }
    prog drupal:buddylist = {
        disabled
        version   = %{V_module_buddylist}
        url       = http://drupal.org/project/Modules
        regex     = buddylist-(__VER__)\.tar\.gz
    }
    prog drupal:codefilter = {
        disabled
        version   = %{V_module_codefilter}
        url       = http://drupal.org/project/Modules
        regex     = codefilter-(__VER__)\.tar\.gz
    }
    prog drupal:commentcloser = {
        disabled
        version   = %{V_module_commentcloser}
        url       = http://drupal.org/project/Modules
        regex     = commentcloser-(__VER__)\.tar\.gz
    }
    prog drupal:customerror = {
        disabled
        version   = %{V_module_customerror}
        url       = http://drupal.org/project/Modules
        regex     = customerror-(__VER__)\.tar\.gz
    }
    prog drupal:contextlinks = {
        disabled
        version   = %{V_module_contextlinks}
        url       = http://drupal.org/project/Modules
        regex     = contextlinks-(__VER__)\.tar\.gz
    }
    prog drupal:daily = {
        disabled
        version   = %{V_module_daily}
        url       = http://drupal.org/project/Modules
        regex     = daily-(__VER__)\.tar\.gz
    }
    prog drupal:diff = {
        disabled
        version   = %{V_module_diff}
        url       = http://drupal.org/project/Modules
        regex     = diff-(__VER__)\.tar\.gz
    }
    prog drupal:event = {
        disabled
        version   = %{V_module_event}
        url       = http://drupal.org/project/Modules
        regex     = event-(__VER__)\.tar\.gz
    }
    prog drupal:excerpt = {
        disabled
        version   = %{V_module_excerpt}
        url       = http://drupal.org/project/Modules
        regex     = excerpt-(__VER__)\.tar\.gz
    }
    prog drupal:feedback = {
        disabled
        version   = %{V_module_feedback}
        url       = http://drupal.org/project/Modules
        regex     = feedback-(__VER__)\.tar\.gz
    }
    prog drupal:filemanager = {
        disabled
        version   = %{V_module_filemanager}
        url       = http://drupal.org/project/Modules
        regex     = filemanager-(__VER__)\.tar\.gz
    }
    prog drupal:filestore2 = {
        disabled
        version   = %{V_module_filestore2}
        url       = http://drupal.org/project/Modules
        regex     = filestore2-(__VER__)\.tar\.gz
    }
    prog drupal:flexinode = {
        disabled
        version   = %{V_module_flexinode}
        url       = http://drupal.org/project/Modules
        regex     = flexinode-(__VER__)\.tar\.gz
    }
    prog drupal:forms = {
        disabled
        version   = %{V_module_forms}
        url       = http://drupal.org/project/Modules
        regex     = forms-(__VER__)\.tar\.gz
    }
    prog drupal:form_mail = {
        disabled
        version   = %{V_module_form_mail}
        url       = http://drupal.org/project/Modules
        regex     = form_mail-(__VER__)\.tar\.gz
    }
    prog drupal:front = {
        disabled
        version   = %{V_module_front}
        url       = http://drupal.org/project/Modules
        regex     = front-(__VER__)\.tar\.gz
    }
    prog drupal:fscache = {
        disabled
        version   = %{V_module_fscache}
        url       = http://drupal.org/project/Modules
        regex     = fscache-(__VER__)\.tar\.gz
    }
    prog drupal:freelinking = {
        disabled
        version   = %{V_module_freelinking}
        url       = http://drupal.org/project/Modules
        regex     = freelinking-(__VER__)\.tar\.gz
    }
    prog drupal:glossary = {
        disabled
        version   = %{V_module_glossary}
        url       = http://drupal.org/project/Modules
        regex     = glossary-(__VER__)\.tar\.gz
    }
    prog drupal:hof = {
        disabled
        version   = %{V_module_hof}
        url       = http://drupal.org/project/Modules
        regex     = hof-(__VER__)\.tar\.gz
    }
    prog drupal:helpedit = {
        disabled
        version   = %{V_module_helpedit}
        url       = http://drupal.org/project/Modules
        regex     = helpedit-(__VER__)\.tar\.gz
    }
    prog drupal:highlight = {
        disabled
        version   = %{V_module_highlight}
        url       = http://drupal.org/project/Modules
        regex     = highlight-(__VER__)\.tar\.gz
    }
    prog drupal:htmlarea = {
        disabled
        version   = %{V_module_htmlarea}
        url       = http://drupal.org/project/Modules
        regex     = htmlarea-(__VER__)\.tar\.gz
    }
    prog drupal:image = {
        disabled
        version   = %{V_module_image}
        url       = http://drupal.org/project/Modules
        regex     = image-(__VER__)\.tar\.gz
    }
    prog drupal:indexpage = {
        disabled
        version   = %{V_module_indexpage}
        url       = http://drupal.org/project/Modules
        regex     = indexpage-(__VER__)\.tar\.gz
    }
    prog drupal:interwiki = {
        disabled
        version   = %{V_module_interwiki}
        url       = http://drupal.org/project/Modules
        regex     = interwiki-(__VER__)\.tar\.gz
    }
    prog drupal:jsdomenu = {
        disabled
        version   = %{V_module_jsdomenu}
        url       = http://drupal.org/project/Modules
        regex     = jsdomenu-(__VER__)\.tar\.gz
    }
    prog drupal:legal = {
        disabled
        version   = %{V_module_legal}
        url       = http://drupal.org/project/Modules
        regex     = legal-(__VER__)\.tar\.gz
    }
    prog drupal:livediscussions = {
        disabled
        version   = %{V_module_livediscussions}
        url       = http://drupal.org/project/Modules
        regex     = livediscussions-(__VER__)\.tar\.gz
    }
    prog drupal:mail = {
        disabled
        version   = %{V_module_mail}
        url       = http://drupal.org/project/Modules
        regex     = mail-(__VER__)\.tar\.gz
    }
    prog drupal:mailalias = {
        disabled
        version   = %{V_module_mailalias}
        url       = http://drupal.org/project/Modules
        regex     = mailalias-(__VER__)\.tar\.gz
    }
    prog drupal:mailhandler = {
        disabled
        version   = %{V_module_mailhandler}
        url       = http://drupal.org/project/Modules
        regex     = mailhandler-(__VER__)\.tar\.gz
    }
    prog drupal:members = {
        disabled
        version   = %{V_module_members}
        url       = http://drupal.org/project/Modules
        regex     = members-(__VER__)\.tar\.gz
    }
    prog drupal:menu_otf = {
        disabled
        version   = %{V_module_menu_otf}
        url       = http://drupal.org/project/Modules
        regex     = menu_otf-(__VER__)\.tar\.gz
    }
    prog drupal:nodewords = {
        disabled
        version   = %{V_module_nodewords}
        url       = http://drupal.org/project/Modules
        regex     = nodewords-(__VER__)\.tar\.gz
    }
    prog drupal:nmoderation = {
        disabled
        version   = %{V_module_nmoderation}
        url       = http://drupal.org/project/Modules
        regex     = nmoderation-(__VER__)\.tar\.gz
    }
    prog drupal:nodevote = {
        disabled
        version   = %{V_module_nodevote}
        url       = http://drupal.org/project/Modules
        regex     = nodevote-(__VER__)\.tar\.gz
    }
    prog drupal:node_import = {
        disabled
        version   = %{V_module_node_import}
        url       = http://drupal.org/project/Modules
        regex     = node_import-(__VER__)\.tar\.gz
    }
    prog drupal:notify = {
        disabled
        version   = %{V_module_notify}
        url       = http://drupal.org/project/Modules
        regex     = notify-(__VER__)\.tar\.gz
    }
    prog drupal:og = {
        disabled
        version   = %{V_module_og}
        url       = http://drupal.org/project/Modules
        regex     = og-(__VER__)\.tar\.gz
    }
    prog drupal:paypal_framework = {
        disabled
        version   = %{V_module_paypal_framework}
        url       = http://drupal.org/project/Modules
        regex     = paypal_framework-(__VER__)\.tar\.gz
    }
    prog drupal:paypal_subscription = {
        disabled
        version   = %{V_module_paypal_subscription}
        url       = http://drupal.org/project/Modules
        regex     = paypal_subscription-(__VER__)\.tar\.gz
    }
    prog drupal:print = {
        disabled
        version   = %{V_module_print}
        url       = http://drupal.org/project/Modules
        regex     = print-(__VER__)\.tar\.gz
    }
    prog drupal:project = {
        disabled
        version   = %{V_module_project}
        url       = http://drupal.org/project/Modules
        regex     = project-(__VER__)\.tar\.gz
    }
    prog drupal:quotes = {
        disabled
        version   = %{V_module_quotes}
        url       = http://drupal.org/project/Modules
        regex     = quotes-(__VER__)\.tar\.gz
    }
    prog drupal:rsvp = {
        disabled
        version   = %{V_module_rsvp}
        url       = http://drupal.org/project/Modules
        regex     = rsvp-(__VER__)\.tar\.gz
    }
    prog drupal:scheduler = {
        disabled
        version   = %{V_module_scheduler}
        url       = http://drupal.org/project/Modules
        regex     = scheduler-(__VER__)\.tar\.gz
    }
    prog drupal:securesite = {
        disabled
        version   = %{V_module_securesite}
        url       = http://drupal.org/project/Modules
        regex     = securesite-(__VER__)\.tar\.gz
    }
    prog drupal:series = {
        disabled
        version   = %{V_module_series}
        url       = http://drupal.org/project/Modules
        regex     = series-(__VER__)\.tar\.gz
    }
    prog drupal:shoutbox = {
        disabled
        version   = %{V_module_shoutbox}
        url       = http://drupal.org/project/Modules
        regex     = shoutbox-(__VER__)\.tar\.gz
    }
    prog drupal:sidecontent = {
        disabled
        version   = %{V_module_sidecontent}
        url       = http://drupal.org/project/Modules
        regex     = sidecontent-(__VER__)\.tar\.gz
    }
    prog drupal:simplenews = {
        disabled
        version   = %{V_module_simplenews}
        url       = http://drupal.org/project/Modules
        regex     = simplenews-(__VER__)\.tar\.gz
    }
    prog drupal:sitemap = {
        disabled
        version   = %{V_module_sitemap}
        url       = http://drupal.org/project/Modules
        regex     = site_map-(__VER__)\.tar\.gz
    }
    prog drupal:sitemenu = {
        disabled
        version   = %{V_module_sitemenu}
        url       = http://drupal.org/project/Modules
        regex     = sitemenu-(__VER__)\.tar\.gz
    }
    prog drupal:smartypants = {
        disabled
        version   = %{V_module_smartypants}
        url       = http://drupal.org/project/Modules
        regex     = smartypants-(__VER__)\.tar\.gz
    }
    prog drupal:smileys = {
        disabled
        version   = %{V_module_smileys}
        url       = http://drupal.org/project/Modules
        regex     = smileys-(__VER__)\.tar\.gz
    }
    prog drupal:spam = {
        disabled
        version   = %{V_module_spam}
        url       = http://drupal.org/project/Modules
        regex     = spam-(__VER__)\.tar\.gz
    }
    prog drupal:subscriptions = {
        disabled
        version   = %{V_module_subscriptions}
        url       = http://drupal.org/project/Modules
        regex     = subscriptions-(__VER__)\.tar\.gz
    }
    prog drupal:summary = {
        disabled
        version   = %{V_module_summary}
        url       = http://drupal.org/project/Modules
        regex     = summary-(__VER__)\.tar\.gz
    }
    prog drupal:survey = {
        disabled
        version   = %{V_module_survey}
        url       = http://drupal.org/project/Modules
        regex     = survey-(__VER__)\.tar\.gz
    }
    prog drupal:syndication = {
        disabled
        version   = %{V_module_syndication}
        url       = http://drupal.org/project/Modules
        regex     = syndication-(__VER__)\.tar\.gz
    }
    prog drupal:taxonomy_block = {
        disabled
        version   = %{V_module_taxonomy_block}
        url       = http://drupal.org/project/Modules
        regex     = taxonomy_block-(__VER__)\.tar\.gz
    }
    prog drupal:taxonomy_browser = {
        disabled
        version   = %{V_module_taxonomy_browser}
        url       = http://drupal.org/project/Modules
        regex     = taxonomy_browser-(__VER__)\.tar\.gz
    }
    prog drupal:taxonomy_context = {
        disabled
        version   = %{V_module_taxonomy_context}
        url       = http://drupal.org/project/Modules
        regex     = taxonomy_context-(__VER__)\.tar\.gz
    }
    prog drupal:taxonomy_dhtml = {
        disabled
        version   = %{V_module_taxonomy_dhtml}
        url       = http://drupal.org/project/Modules
        regex     = taxonomy_dhtml-(__VER__)\.tar\.gz
    }
    prog drupal:taxonomy_xml = {
        disabled
        version   = %{V_module_taxonomy_xml}
        url       = http://drupal.org/project/Modules
        regex     = taxonomy_xml-(__VER__)\.tar\.gz
    }
    prog drupal:taxonomy_menu = {
        disabled
        version   = %{V_module_taxonomy_menu}
        url       = http://drupal.org/project/Modules
        regex     = taxonomy_menu-(__VER__)\.tar\.gz
    }
    prog drupal:taxonomy_multi_edit = {
        disabled
        version   = %{V_module_taxonomy_multi_edit}
        url       = http://drupal.org/project/Modules
        regex     = taxonomy_multi_edit-(__VER__)\.tar\.gz
    }
    prog drupal:taxonomy_theme = {
        disabled
        version   = %{V_module_taxonomy_theme}
        url       = http://drupal.org/project/Modules
        regex     = taxonomy_theme-(__VER__)\.tar\.gz
    }
    prog drupal:textile = {
        disabled
        version   = %{V_module_textile}
        url       = http://drupal.org/project/Modules
        regex     = textile-(__VER__)\.tar\.gz
    }
    prog drupal:theme_editor = {
        disabled
        version   = %{V_module_theme_editor}
        url       = http://drupal.org/project/Modules
        regex     = theme_editor-(__VER__)\.tar\.gz
    }
    prog drupal:tinymce = {
        disabled
        version   = %{V_module_tinymce}
        url       = http://drupal.org/project/Modules
        regex     = tinymce-(__VER__)\.tar\.gz
    }
    prog drupal:trackback = {
        disabled
        version   = %{V_module_trackback}
        url       = http://drupal.org/project/Modules
        regex     = trackback-(__VER__)\.tar\.gz
    }
    prog drupal:troll = {
        disabled
        version   = %{V_module_troll}
        url       = http://drupal.org/project/Modules
        regex     = troll-(__VER__)\.tar\.gz
    }
    prog drupal:urlfilter = {
        disabled
        version   = %{V_module_urlfilter}
        url       = http://drupal.org/project/Modules
        regex     = urlfilter-(__VER__)\.tar\.gz
    }
    prog drupal:variable = {
        disabled
        version   = %{V_module_variable}
        url       = http://drupal.org/project/Modules
        regex     = variable-(__VER__)\.tar\.gz
    }
    prog drupal:vimcolor = {
        disabled
        version   = %{V_module_vimcolor}
        url       = http://drupal.org/project/Modules
        regex     = vimcolor-(__VER__)\.tar\.gz
    }
    prog drupal:webform = {
        disabled
        version   = %{V_module_webform}
        url       = http://drupal.org/project/Modules
        regex     = webform-(__VER__)\.tar\.gz
    }
    prog drupal:weblink = {
        disabled
        version   = %{V_module_weblink}
        url       = http://drupal.org/project/Modules
        regex     = weblink-(__VER__)\.tar\.gz
    }
    prog drupal:webserver_auth = {
        disabled
        version   = %{V_module_webserver_auth}
        url       = http://drupal.org/project/Modules
        regex     = webserver_auth-(__VER__)\.tar\.gz
    }
    prog drupal:week = {
        disabled
        version   = %{V_module_week}
        url       = http://drupal.org/project/Modules
        regex     = week-(__VER__)\.tar\.gz
    }
    prog drupal:wiki = {
        disabled
        version   = %{V_module_wiki}
        url       = http://drupal.org/project/Modules
        regex     = wiki-(__VER__)\.tar\.gz
    }
    prog drupal:wordfilter = {
        disabled
        version   = %{V_module_wordfilter}
        url       = http://drupal.org/project/Modules
        regex     = wordfilter-(__VER__)\.tar\.gz
    }
    prog drupal:workspace = {
        disabled
        version   = %{V_module_workspace}
        url       = http://drupal.org/project/Modules
        regex     = workspace-(__VER__)\.tar\.gz
    }
    prog drupal:phptemplate = {
        disabled
        version   = %{V_engine_phptemplate}
        url       = http://drupal.org/project/Theme%20engines
        regex     = phptemplate-(__VER__)\.tar\.gz
    }
    prog drupal:spreadfirefox = {
        disabled
        version   = %{V_theme_spreadfirefox}
        url       = http://drupal.org/project/Themes
        regex     = spreadfirefox-(__VER__)\.tar\.gz
    }
    prog drupal:democratica = {
        disabled
        version   = %{V_theme_democratica}
        url       = http://drupal.org/project/Themes
        regex     = democratica-(__VER__)\.tar\.gz
    }
    prog drupal:friendselectric = {
        disabled
        version   = %{V_theme_friendselectric}
        url       = http://drupal.org/project/Themes
        regex     = friendselectric-(__VER__)\.tar\.gz
    }
    prog drupal:kubrick = {
        disabled
        version   = %{V_theme_kubrick}
        url       = http://drupal.org/project/Themes
        regex     = kubrick-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -D -T -a 1
    %setup -q -D -T -a 2
    %setup -q -D -T -a 3
    %setup -q -D -T -a 4
    %setup -q -D -T -a 5
    %setup -q -D -T -a 6
    %setup -q -D -T -a 7
    %setup -q -D -T -a 8
    %setup -q -D -T -a 9
    %setup -q -D -T -a 10
    %setup -q -D -T -a 11
    %setup -q -D -T -a 12
    %setup -q -D -T -a 13
    %setup -q -D -T -a 14
    %setup -q -D -T -a 15
    %setup -q -D -T -a 16
    %setup -q -D -T -a 17
    %setup -q -D -T -a 18
    %setup -q -D -T -a 19
    %setup -q -D -T -a 20
    %setup -q -D -T -a 21
    %setup -q -D -T -a 22
    %setup -q -D -T -a 23
    %setup -q -D -T -a 24
    %setup -q -D -T -a 25
    %setup -q -D -T -a 26
    %setup -q -D -T -a 27
    %setup -q -D -T -a 28
    %setup -q -D -T -a 29
    %setup -q -D -T -a 30
    %setup -q -D -T -a 31
    %setup -q -D -T -a 32
    %setup -q -D -T -a 33
    %setup -q -D -T -a 34
    %setup -q -D -T -a 35
    %setup -q -D -T -a 36
    %setup -q -D -T -a 37
    %setup -q -D -T -a 38
    %setup -q -D -T -a 39
    %setup -q -D -T -a 40
    %setup -q -D -T -a 41
    %setup -q -D -T -a 42
    %setup -q -D -T -a 43
    %setup -q -D -T -a 44
    %setup -q -D -T -a 45
    %setup -q -D -T -a 46
    %setup -q -D -T -a 47
    %setup -q -D -T -a 48
    %setup -q -D -T -a 49
    %setup -q -D -T -a 50
    %setup -q -D -T -a 51
    %setup -q -D -T -a 52
    %setup -q -D -T -a 53
    %setup -q -D -T -a 54
    %setup -q -D -T -a 55
    %setup -q -D -T -a 56
    %setup -q -D -T -a 57
    %setup -q -D -T -a 58
    %setup -q -D -T -a 59
    %setup -q -D -T -a 60
    %setup -q -D -T -a 61
    %setup -q -D -T -a 62
    %setup -q -D -T -a 63
    %setup -q -D -T -a 64
    %setup -q -D -T -a 65
    %setup -q -D -T -a 66
    %setup -q -D -T -a 67
    %setup -q -D -T -a 68
    %setup -q -D -T -a 69
    %setup -q -D -T -a 70
    %setup -q -D -T -a 71
    %setup -q -D -T -a 72
    %setup -q -D -T -a 73
    %setup -q -D -T -a 74
    %setup -q -D -T -a 75
    %setup -q -D -T -a 76
    %setup -q -D -T -a 77
    %setup -q -D -T -a 78
    %setup -q -D -T -a 79
    %setup -q -D -T -a 80
    %setup -q -D -T -a 81
    %setup -q -D -T -a 82
    %setup -q -D -T -a 83
    %setup -q -D -T -a 84
    %setup -q -D -T -a 85
    %setup -q -D -T -a 86
    %setup -q -D -T -a 87
    %setup -q -D -T -a 88
    %setup -q -D -T -a 89
    %setup -q -D -T -a 90
    %setup -q -D -T -a 91
    %setup -q -D -T -a 92
    %setup -q -D -T -a 93
    %setup -q -D -T -a 94
    %setup -q -D -T -a 95
    %setup -q -D -T -a 96

%build

%install
    #   create installation hierarchy
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/drupal \
        $RPM_BUILD_ROOT%{l_prefix}/share/drupal \
        $RPM_BUILD_ROOT%{l_prefix}/var/drupal/files \
        $RPM_BUILD_ROOT%{l_prefix}/var/drupal/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/drupal/log

    #   install all files and strip down installation afterwards
    cp -rp drupal-%{V_drupal}/* drupal-%{V_drupal}/.[a-z]* \
        $RPM_BUILD_ROOT%{l_prefix}/share/drupal/
    ( cd $RPM_BUILD_ROOT%{l_prefix}/share/drupal
      rm -f .htaccess
      rm -rf database/database.pgsql
      rm -rf scripts
      rm -f [A-Z]*.txt
      chmod a-x modules/*.module
    ) || exit $?

    #   move configuration location
    mv $RPM_BUILD_ROOT%{l_prefix}/share/drupal/sites/default \
       $RPM_BUILD_ROOT%{l_prefix}/etc/drupal/default
    mkdir $RPM_BUILD_ROOT%{l_prefix}/etc/drupal/default/themes
    rmdir $RPM_BUILD_ROOT%{l_prefix}/share/drupal/sites
    %{l_shtool} mkln -t -s \
       $RPM_BUILD_ROOT%{l_prefix}/etc/drupal \
       $RPM_BUILD_ROOT%{l_prefix}/share/drupal/sites
    %{l_shtool} mkln -s \
       $RPM_BUILD_ROOT%{l_prefix}/var/drupal/files \
       $RPM_BUILD_ROOT%{l_prefix}/share/drupal/files

    #   install add-on module
    %{l_shtool} mkdir -f -p -m 755 \
       $RPM_BUILD_ROOT%{l_prefix}/share/drupal/modules/extra
    for module in \
        adminblock \
        adsense \
        article \
        attachment \
        banner \
        blogtheme \
        bookmarks \
        buddylist \
        codefilter \
        commentcloser \
        customerror \
        contextlinks \
        daily \
        diff \
        event \
        excerpt \
        feedback \
        filemanager \
        filestore2 \
        flexinode \
        forms \
        form_mail \
        front \
        fscache \
        freelinking \
        glossary \
        hof \
        helpedit \
        highlight \
        htmlarea \
        image \
        indexpage \
        interwiki \
        jsdomenu \
        legal \
        livediscussions \
        mail \
        mailalias \
        mailhandler \
        members \
        menu_otf \
        nodewords \
        nmoderation \
        nodevote \
        node_import \
        notify \
        og \
        paypal_framework \
        paypal_subscription \
        print \
        project \
        quotes \
        rsvp \
        scheduler \
        securesite \
        series \
        shoutbox \
        sidecontent \
        simplenews \
        site_map \
        sitemenu \
        smartypants \
        smileys \
        spam \
        subscriptions \
        summary \
        survey \
        syndication \
        taxonomy_block \
        taxonomy_browser \
        taxonomy_context \
        taxonomy_dhtml \
        taxonomy_xml \
        taxonomy_menu \
        taxonomy_multi_edit \
        taxonomy_theme \
        textile \
        theme_editor \
        tinymce \
        trackback \
        troll \
        urlfilter \
        variable \
        vimcolor \
        webform \
        weblink \
        webserver_auth \
        week \
        wiki \
        wordfilter \
        workspace \
    ; do
        ( cd $module
          rm -f CHANGELOG* Changelog* CREDITS* INSTALL* LICENSE* README* TODO* || true
          rm -f */CHANGELOG* */Changelog* */CREDITS* */INSTALL* */LICENSE* */README* */TODO* || true
          rm -rf doc po || true
          rm -rf */doc */po || true
        ) || exit $?
        cp -rp $module $RPM_BUILD_ROOT%{l_prefix}/share/drupal/modules/extra/
    done

    #   install add-on template engine
    %{l_shtool} mkdir -f -p -m 755 \
       $RPM_BUILD_ROOT%{l_prefix}/share/drupal/themes/engines/phptemplate
    ( cd phptemplate
      cp -p *.engine *.php \
          $RPM_BUILD_ROOT%{l_prefix}/share/drupal/themes/engines/phptemplate/
    ) || exit $?

    #   install add-on themes
    for theme in \
        spreadfirefox \
        democratica \
        friendselectric \
        kubrick \
    ; do
        ( cd $theme
          rm -f CHANGELOG* Changelog* CREDITS* INSTALL* LICENSE* README* TODO* || true
          rm -f */CHANGELOG* */Changelog* */CREDITS* */INSTALL* */LICENSE* */README* */TODO* || true
        ) || exit $?
        cp -rp $theme $RPM_BUILD_ROOT%{l_prefix}/share/drupal/themes/
    done

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.drupal} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install MySQL database setup script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE drupal-setup.sh} $RPM_BUILD_ROOT%{l_prefix}/sbin/drupal-setup

    #   install Cron job script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE drupal-cron.sh} $RPM_BUILD_ROOT%{l_prefix}/sbin/drupal-cron

    #   install custom Apache configuration
    l_hostname=`%{l_shtool} echo -e %h`
    l_domainname=`%{l_shtool} echo -e %d | cut -c2-`
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        -e "s;@l_hostname@;$l_hostname;g" \
        -e "s;@l_domainname@;$l_domainname;g" \
        %{SOURCE drupal-apache.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/drupal/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/drupal/*' \
        '%config %{l_prefix}/etc/drupal/*/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/drupal/default/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/share/drupal' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/drupal' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/drupal/files'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    if [ $1 -eq 1 ]; then
        #   display final hints on initial installation
        ( echo "1. To complete this installation of Drupal please start MySQL and"
          echo "   initialize the Drupal database like this:"
          echo "     \$ $RPM_INSTALL_PREFIX/etc/rc mysql start"
          echo "     \$ $RPM_INSTALL_PREFIX/sbin/drupal-setup"
          echo "   But remember to configure your MySQL installation first."
          echo "   At least set a MySQL administrator password in:"
          echo "     \$ $RPM_INSTALL_PREFIX/etc/mysql/my.pwd"
          echo ""
          echo "2. By default, Drupal is run by the OpenPKG cron jobs only every"
          echo "   15 minutes. To run Drupal every 5 minutes for more granular"
          echo "   data gathering, set this variable:"
          echo "     # $RPM_INSTALL_PREFIX/etc/rc.conf:"
          echo "     drupal_cron=\"no\""
          echo "   and insert a new cronjob for user %{l_rusr}"
          echo "     # system crontab:"
          echo "     */5 * * * * %{l_rusr} $RPM_INSTALL_PREFIX/sbin/drupal-cron"
          echo ""
          echo "3. By default, Drupal runs its own Apache server on IPv4 address"
          echo "   127.0.0.1, TCP port 80. Please change this by editing the"
          echo "   \"Port 80\" and \"Listen 127.0.0.1:80\" directives in"
          echo "   $RPM_INSTALL_PREFIX/etc/drupal/drupal-apache.conf"
          echo "   Also do not forget to adjust the \$base_url variable in:"
          echo "   $RPM_INSTALL_PREFIX/etc/drupal/default/settings.php"
          echo ""
          echo "4. After this postinstallation, start Drupal by running"
          echo "     \$ $RPM_INSTALL_PREFIX/etc/rc drupal start"
          echo "   and connect with a browser to:"
          echo "     http://127.0.0.1:80/"
          echo "   Create an account and login. The first account will"
          echo "   automatically become the main administrator account"
          echo "   with total control over your Drupal site."
        ) | %{l_rpmtool} msg -b -t notice
    fi
    if [ $1 -eq 2 ]; then
        #   display final hints on update installation
        ( echo "Please perform a Drupal database upgrade by visiting the"
          echo "     http://127.0.0.1:80/update.php"
          echo "page on your Drupal website."
        ) | %{l_rpmtool} msg -b -t notice

        #   after upgrade, restart service
        eval `%{l_rc} drupal status 2>/dev/null`
        [ ".$drupal_active" = .yes ] && %{l_rc} drupal restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove log files
        %{l_rc} drupal stop 2>/dev/null
        rm -f $RPM_INSTALL_PREFIX/var/drupal/log/* >/dev/null 2>&1 || true
        rm -f $RPM_INSTALL_PREFIX/var/drupal/run/* >/dev/null 2>&1 || true
    fi
    exit 0

