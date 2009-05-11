##
##  drupal.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   package versions (core)
%define       V_drupal                     6.11

#   package versions (extension modules)
%define       V_module_acl                 6.x-1.0-rc1
%define       V_module_activemenu          6.x-1.x-dev
%define       V_module_activitystream      6.x-1.0-beta1
%define       V_module_adminrole           6.x-1.1
%define       V_module_akismet             6.x-1.0-beta1
%define       V_module_ajax                6.x-1.14
%define       V_module_alt_login           6.x-1.0
%define       V_module_archive             6.x-1.3
%define       V_module_atom                6.x-1.1
%define       V_module_autologout          6.x-2.2
%define       V_module_avatar_selection    6.x-1.5
%define       V_module_backlinks           6.x-1.x-dev
%define       V_module_backup_migrate      6.x-1.2
%define       V_module_biblio              6.x-1.4
%define       V_module_captcha             6.x-1.0-rc2
%define       V_module_captcha_pack        6.x-1.0-beta1
%define       V_module_cck                 6.x-2.2
%define       V_module_cck_blocks          6.x-1.1
%define       V_module_cck_fieldgroup_tabs 6.x-1.x-dev
%define       V_module_citation_filter     6.x-2.0
%define       V_module_clickpath           6.x-1.1
%define       V_module_codefilter          6.x-1.0
%define       V_module_collapsiblock       6.x-1.x-dev
%define       V_module_comment_subject     6.x-1.4
%define       V_module_comment_subscribe   6.x-1.2
%define       V_module_condition           6.x-2.5
%define       V_module_contemplate         6.x-1.0
%define       V_module_countdowntimer      6.x-2.20
%define       V_module_css_injector        6.x-1.3
%define       V_module_custom_breadcrumbs  6.x-1.4
%define       V_module_customfilter        6.x-1.x-dev
%define       V_module_daily               6.x-1.1
%define       V_module_dashplayer          6.x-1.5
%define       V_module_devel               6.x-1.16
%define       V_module_dhtml_menu          6.x-3.4
%define       V_module_diff                6.x-2.0
%define       V_module_dir_listing         6.x-1.0-beta1
%define       V_module_download_count      6.x-1.3
%define       V_module_email_registration  6.x-1.1
%define       V_module_epublish            6.x-1.0
%define       V_module_event               6.x-2.x-dev
%define       V_module_exhibit             6.x-1.x-dev
%define       V_module_extlink             6.x-1.7
%define       V_module_faq                 6.x-1.8
%define       V_module_faq_ask             6.x-1.2
%define       V_module_fasttoggle          6.x-1.3
%define       V_module_fckeditor           6.x-1.3
%define       V_module_feature             6.x-1.x-dev
%define       V_module_feedapi             6.x-1.6
%define       V_module_filebrowser         6.x-1.4
%define       V_module_fileframework       6.x-1.0-alpha2
%define       V_module_fivestar            6.x-1.15
%define       V_module_flag_content        6.x-1.x-dev
%define       V_module_flash_gallery       6.x-1.x-dev
%define       V_module_flashnode           6.x-3.1
%define       V_module_flashvideo          6.x-1.4
%define       V_module_flexifilter         6.x-2.x-dev
%define       V_module_flexifilter_cite    6.x-1.0
%define       V_module_footermap           6.x-1.5
%define       V_module_footnotes           6.x-2.1
%define       V_module_forum_access        6.x-1.x-dev
%define       V_module_forumthread         6.x-1.1
%define       V_module_freelinking         6.x-1.7
%define       V_module_front               6.x-1.2
%define       V_module_g2                  6.x-1.x-dev
%define       V_module_geshifilter         6.x-1.2
%define       V_module_globalredirect      6.x-1.2
%define       V_module_glossary            6.x-1.6
%define       V_module_gotwo               6.x-1.0
%define       V_module_headerimage         6.x-1.x-dev
%define       V_module_helpers             6.x-1.1
%define       V_module_htmlawed            6.x-2.6
%define       V_module_http_action         6.x-1.x-dev
%define       V_module_httpauth            6.x-1.2
%define       V_module_i18n                6.x-1.0
%define       V_module_iconizer            6.x-1.1
%define       V_module_image               6.x-1.0-alpha2
%define       V_module_image_caption       6.x-2.3
%define       V_module_imce                6.x-1.2
%define       V_module_imceimage           6.x-1.x-dev
%define       V_module_img_assist          6.x-1.0
%define       V_module_img_filter          6.x-2.2
%define       V_module_int_meta            6.x-1.0-beta
%define       V_module_jquery_plugin       6.x-1.7
%define       V_module_jscrollpane         6.x-1.0
%define       V_module_jsmath              6.x-1.1
%define       V_module_jstools             6.x-1.0
%define       V_module_jtooltips           6.x-1.8
%define       V_module_jq_maphilight       6.x-1.0-beta1
%define       V_module_jump                6.x-1.0
%define       V_module_lightbox2           6.x-1.9
%define       V_module_link                6.x-2.5
%define       V_module_local_menu          6.x-1.5
%define       V_module_logging_alerts      6.x-1.3
%define       V_module_login_destination   6.x-2.3
%define       V_module_markitup            6.x-1.x-dev
%define       V_module_marksmarty          6.x-1.0
%define       V_module_menu_breadcrumb     6.x-1.1
%define       V_module_menutree            6.x-1.3
%define       V_module_modr8               6.x-1.1
%define       V_module_multisite_manager   6.x-1.0-alpha1
%define       V_module_multisite_search    6.x-1.1
%define       V_module_nice_menus          6.x-1.3
%define       V_module_nicedit             6.x-1.x-dev
%define       V_module_node_clone          6.x-1.0
%define       V_module_node_privacy_byrole 6.x-1.4
%define       V_module_nodeauthor          6.x-1.8
%define       V_module_nodehierarchy       6.x-1.2
%define       V_module_nodeupdates         6.x-1.0
%define       V_module_pagestyle           6.x-1.3
%define       V_module_pathauto            6.x-1.1
%define       V_module_pathfilter          6.x-1.0
%define       V_module_persistent_login    6.x-1.4-beta2
%define       V_module_pingback            6.x-1.0
%define       V_module_pngfix              6.x-1.0
%define       V_module_popups              6.x-1.3
%define       V_module_porterstemmer       6.x-1.0
%define       V_module_print               6.x-1.0
%define       V_module_protected_node      6.x-1.5
%define       V_module_qamodules           6.x-1.0-beta
%define       V_module_quotes              6.x-1.30
%define       V_module_recent_changes      6.x-1.x-dev
%define       V_module_rest_server         6.x-1.0
%define       V_module_revisiontags        6.x-1.0
%define       V_module_scheduler           6.x-1.3
%define       V_module_schema              6.x-1.3
%define       V_module_search404           6.x-1.4
%define       V_module_sections            6.x-1.2
%define       V_module_services            6.x-0.13
%define       V_module_shadowbox           6.x-2.1
%define       V_module_shoutbox            6.x-1.0
%define       V_module_simplefeed          6.x-1.x-dev
%define       V_module_slideshow_creator   6.x-1.32
%define       V_module_splash              6.x-2.3
%define       V_module_stringoverrides     6.x-1.7
%define       V_module_subscriptions       6.x-1.0-beta3
%define       V_module_supernav            6.x-1.0
%define       V_module_switchtheme         6.x-1.0
%define       V_module_table_altrow        6.x-1.1
%define       V_module_tablemanager        6.x-1.x-dev
%define       V_module_tableofcontents     6.x-2.2
%define       V_module_tabs                6.x-1.0
%define       V_module_taxonomy_browser    6.x-1.4
%define       V_module_taxonomy_delegate   6.x-1.3
%define       V_module_taxonomy_lite       6.x-1.3
%define       V_module_taxonomy_manager    6.x-1.0
%define       V_module_taxonomy_vtn        6.x-1.2
%define       V_module_teleport            6.x-1.3
%define       V_module_textsize            6.x-1.3
%define       V_module_texy                6.x-1.3
%define       V_module_themebuilder        6.x-1.x-dev
%define       V_module_themesettingsapi    6.x-1.4
%define       V_module_tinymce             6.x-1.1-dev
%define       V_module_tinytinymce         6.x-1.12
%define       V_module_token               6.x-1.11
%define       V_module_trackback           6.x-1.2
%define       V_module_trash               6.x-1.1
%define       V_module_twikifilter         6.x-1.x-dev
%define       V_module_upload_image        6.x-1.x-dev
%define       V_module_util                6.x-2.3
%define       V_module_views               6.x-2.5
%define       V_module_virtual_site        6.x-1.3
%define       V_module_vocabindex          6.x-2.1
%define       V_module_votingapi           6.x-2.0-rc1
%define       V_module_weather             6.x-5.5
%define       V_module_wishlist            6.x-2.3
%define       V_module_wysiwyg             6.x-1.1
%define       V_module_wysiwyg_filter      6.x-1.2
%define       V_module_xmlcontent          6.x-1.x-dev
%define       V_module_xmlsitemap          6.x-0.x-dev
%define       V_module_xstandard           6.x-1.1
%define       V_module_yui                 6.x-1.1-2
%define       V_module_yui_calendar        6.x-1.1-4
%define       V_module_yui_editor          6.x-2.33
%define       V_module_yuimenu             6.x-1.1
%define       V_module_zeitgeist           6.x-1.x-dev

#   package versions (additional themes)
%define       V_theme_alek_2_0             6.x-1.x-dev
%define       V_theme_amadou               6.x-1.1
%define       V_theme_barlow               6.x-1.0
%define       V_theme_barron               6.x-1.0
%define       V_theme_bluebreeze           6.x-1.x-dev
%define       V_theme_deco                 6.x-1.1
%define       V_theme_framework            6.x-2.4
%define       V_theme_fourseasons          6.x-2.0
%define       V_theme_nista                6.x-4.4
%define       V_theme_sky                  6.x-1.1
%define       V_theme_zen                  6.x-1.0

#   package versions (auxilliary libraries)
%define       V_aux_jquery                 1.2.6
%define       V_aux_fckeditor              2.6.4
%define       V_aux_geshi                  1.0.8.3
%define       V_aux_simplepie              1.1.1
%define       V_aux_tinymce                2_1_3
%define       V_aux_dompdf                 0.5.1
%define       V_aux_shadowbox              2.0
%define       V_aux_dashplayer             132

#   package information
Name:         drupal
Summary:      Content Management Platform
URL:          http://www.drupal.org/
Vendor:       Dries Buytaert et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        CMS
License:      GPL
Version:      %{V_drupal}
Release:      20090511

#   package options
%option       with_mysql   yes
%option       with_pgsql   no
%option       with_dcron   no

#   checking for option conflicts
%if "%{with_mysql}" == "no" && "%{with_pgsql}" == "no"
    %{error:one of the build-time options 'with_mysql' or 'with_pgsql' have to be enabled}
%endif
%if "%{with_mysql}" == "yes" && "%{with_pgsql}" == "yes"
    %{error:only one of the build-time options 'with_mysql' or 'with_pgsql' can be enabled at a time}
%endif

#   list of sources
Source0:      http://ftp.drupal.org/files/projects/drupal-%{V_drupal}.tar.gz
Source1:      http://ftp.drupal.org/files/projects/acl-%{V_module_acl}.tar.gz
Source2:      http://ftp.drupal.org/files/projects/activemenu-%{V_module_activemenu}.tar.gz
Source3:      http://ftp.drupal.org/files/projects/activitystream-%{V_module_activitystream}.tar.gz
Source4:      http://ftp.drupal.org/files/projects/adminrole-%{V_module_adminrole}.tar.gz
Source5:      http://ftp.drupal.org/files/projects/akismet-%{V_module_akismet}.tar.gz
Source6:      http://ftp.drupal.org/files/projects/ajax-%{V_module_ajax}.tar.gz
Source7:      http://ftp.drupal.org/files/projects/alt_login-%{V_module_alt_login}.tar.gz
Source8:      http://ftp.drupal.org/files/projects/archive-%{V_module_archive}.tar.gz
Source9:      http://ftp.drupal.org/files/projects/atom-%{V_module_atom}.tar.gz
Source10:     http://ftp.drupal.org/files/projects/autologout-%{V_module_autologout}.tar.gz
Source11:     http://ftp.drupal.org/files/projects/avatar_selection-%{V_module_avatar_selection}.tar.gz
Source12:     http://ftp.drupal.org/files/projects/backlinks-%{V_module_backlinks}.tar.gz
Source13:     http://ftp.drupal.org/files/projects/backup_migrate-%{V_module_backup_migrate}.tar.gz
Source14:     http://ftp.drupal.org/files/projects/biblio-%{V_module_biblio}.tar.gz
Source15:     http://ftp.drupal.org/files/projects/captcha-%{V_module_captcha}.tar.gz
Source16:     http://ftp.drupal.org/files/projects/captcha_pack-%{V_module_captcha_pack}.tar.gz
Source17:     http://ftp.drupal.org/files/projects/cck-%{V_module_cck}.tar.gz
Source18:     http://ftp.drupal.org/files/projects/cck_blocks-%{V_module_cck_blocks}.tar.gz
Source19:     http://ftp.drupal.org/files/projects/cck_fieldgroup_tabs-%{V_module_cck_fieldgroup_tabs}.tar.gz
Source20:     http://ftp.drupal.org/files/projects/citation_filter-%{V_module_citation_filter}.tar.gz
Source21:     http://ftp.drupal.org/files/projects/clickpath-%{V_module_clickpath}.tar.gz
Source22:     http://ftp.drupal.org/files/projects/codefilter-%{V_module_codefilter}.tar.gz
Source23:     http://ftp.drupal.org/files/projects/collapsiblock-%{V_module_collapsiblock}.tar.gz
Source24:     http://ftp.drupal.org/files/projects/comment_subject-%{V_module_comment_subject}.tar.gz
Source25:     http://ftp.drupal.org/files/projects/comment_subscribe-%{V_module_comment_subscribe}.tar.gz
Source26:     http://ftp.drupal.org/files/projects/condition-%{V_module_condition}.tar.gz
Source27:     http://ftp.drupal.org/files/projects/contemplate-%{V_module_contemplate}.tar.gz
Source28:     http://ftp.drupal.org/files/projects/countdowntimer-%{V_module_countdowntimer}.tar.gz
Source29:     http://ftp.drupal.org/files/projects/css_injector-%{V_module_css_injector}.tar.gz
Source30:     http://ftp.drupal.org/files/projects/custom_breadcrumbs-%{V_module_custom_breadcrumbs}.tar.gz
Source31:     http://ftp.drupal.org/files/projects/customfilter-%{V_module_customfilter}.tar.gz
Source32:     http://ftp.drupal.org/files/projects/daily-%{V_module_daily}.tar.gz
Source33:     http://ftp.drupal.org/files/projects/dashplayer-%{V_module_dashplayer}.tar.gz
Source34:     http://ftp.drupal.org/files/projects/devel-%{V_module_devel}.tar.gz
Source35:     http://ftp.drupal.org/files/projects/dhtml_menu-%{V_module_dhtml_menu}.tar.gz
Source36:     http://ftp.drupal.org/files/projects/diff-%{V_module_diff}.tar.gz
Source37:     http://ftp.drupal.org/files/projects/dir_listing-%{V_module_dir_listing}.tar.gz
Source38:     http://ftp.drupal.org/files/projects/download_count-%{V_module_download_count}.tar.gz
Source39:     http://ftp.drupal.org/files/projects/email_registration-%{V_module_email_registration}.tar.gz
Source40:     http://ftp.drupal.org/files/projects/epublish-%{V_module_epublish}.tar.gz
Source41:     http://ftp.drupal.org/files/projects/event-%{V_module_event}.tar.gz
Source42:     http://ftp.drupal.org/files/projects/exhibit-%{V_module_exhibit}.tar.gz
Source43:     http://ftp.drupal.org/files/projects/extlink-%{V_module_extlink}.tar.gz
Source44:     http://ftp.drupal.org/files/projects/faq-%{V_module_faq}.tar.gz
Source45:     http://ftp.drupal.org/files/projects/faq_ask-%{V_module_faq_ask}.tar.gz
Source46:     http://ftp.drupal.org/files/projects/fasttoggle-%{V_module_fasttoggle}.tar.gz
Source47:     http://ftp.drupal.org/files/projects/fckeditor-%{V_module_fckeditor}.tar.gz
Source48:     http://ftp.drupal.org/files/projects/feature-%{V_module_feature}.tar.gz
Source49:     http://ftp.drupal.org/files/projects/feedapi-%{V_module_feedapi}.tar.gz
Source50:     http://ftp.drupal.org/files/projects/filebrowser-%{V_module_filebrowser}.tar.gz
Source51:     http://ftp.drupal.org/files/projects/fileframework-%{V_module_fileframework}.tar.gz
Source52:     http://ftp.drupal.org/files/projects/fivestar-%{V_module_fivestar}.tar.gz
Source53:     http://ftp.drupal.org/files/projects/flag_content-%{V_module_flag_content}.tar.gz
Source54:     http://ftp.drupal.org/files/projects/flash_gallery-%{V_module_flash_gallery}.tar.gz
Source55:     http://ftp.drupal.org/files/projects/flashnode-%{V_module_flashnode}.tar.gz
Source56:     http://ftp.drupal.org/files/projects/flashvideo-%{V_module_flashvideo}.tar.gz
Source57:     http://ftp.drupal.org/files/projects/flexifilter-%{V_module_flexifilter}.tar.gz
Source58:     http://ftp.drupal.org/files/projects/flexifilter_cite-%{V_module_flexifilter_cite}.tar.gz
Source59:     http://ftp.drupal.org/files/projects/footermap-%{V_module_footermap}.tar.gz
Source60:     http://ftp.drupal.org/files/projects/footnotes-%{V_module_footnotes}.tar.gz
Source61:     http://ftp.drupal.org/files/projects/forum_access-%{V_module_forum_access}.tar.gz
Source62:     http://ftp.drupal.org/files/projects/forumthread-%{V_module_forumthread}.tar.gz
Source63:     http://ftp.drupal.org/files/projects/freelinking-%{V_module_freelinking}.tar.gz
Source64:     http://ftp.drupal.org/files/projects/front-%{V_module_front}.tar.gz
Source65:     http://ftp.drupal.org/files/projects/g2-%{V_module_g2}.tar.gz
Source66:     http://ftp.drupal.org/files/projects/geshifilter-%{V_module_geshifilter}.tar.gz
Source67:     http://ftp.drupal.org/files/projects/globalredirect-%{V_module_globalredirect}.tar.gz
Source68:     http://ftp.drupal.org/files/projects/glossary-%{V_module_glossary}.tar.gz
Source69:     http://ftp.drupal.org/files/projects/gotwo-%{V_module_gotwo}.tar.gz
Source70:     http://ftp.drupal.org/files/projects/headerimage-%{V_module_headerimage}.tar.gz
Source71:     http://ftp.drupal.org/files/projects/helpers-%{V_module_helpers}.tar.gz
Source72:     http://ftp.drupal.org/files/projects/htmLawed-%{V_module_htmlawed}.tar.gz
Source73:     http://ftp.drupal.org/files/projects/http_action-%{V_module_http_action}.tar.gz
Source74:     http://ftp.drupal.org/files/projects/httpauth-%{V_module_httpauth}.tar.gz
Source75:     http://ftp.drupal.org/files/projects/i18n-%{V_module_i18n}.tar.gz
Source76:     http://ftp.drupal.org/files/projects/iconizer-%{V_module_iconizer}.tar.gz
Source77:     http://ftp.drupal.org/files/projects/image-%{V_module_image}.tar.gz
Source78:     http://ftp.drupal.org/files/projects/image_caption-%{V_module_image_caption}.tar.gz
Source79:     http://ftp.drupal.org/files/projects/imce-%{V_module_imce}.tar.gz
Source80:     http://ftp.drupal.org/files/projects/imceimage-%{V_module_imceimage}.tar.gz
Source81:     http://ftp.drupal.org/files/projects/img_assist-%{V_module_img_assist}.tar.gz
Source82:     http://ftp.drupal.org/files/projects/img_filter-%{V_module_img_filter}.tar.gz
Source83:     http://ftp.drupal.org/files/projects/int_meta-%{V_module_int_meta}.tar.gz
Source84:     http://ftp.drupal.org/files/projects/jquery_plugin-%{V_module_jquery_plugin}.tar.gz
Source85:     http://ftp.drupal.org/files/projects/jscrollpane-%{V_module_jscrollpane}.tar.gz
Source86:     http://ftp.drupal.org/files/projects/jsmath-%{V_module_jsmath}.tar.gz
Source87:     http://ftp.drupal.org/files/projects/jstools-%{V_module_jstools}.tar.gz
Source88:     http://ftp.drupal.org/files/projects/jtooltips-%{V_module_jtooltips}.tar.gz
Source89:     http://ftp.drupal.org/files/projects/jq_maphilight-%{V_module_jq_maphilight}.tar.gz
Source90:     http://ftp.drupal.org/files/projects/jump-%{V_module_jump}.tar.gz
Source91:     http://ftp.drupal.org/files/projects/lightbox2-%{V_module_lightbox2}.tar.gz
Source92:     http://ftp.drupal.org/files/projects/link-%{V_module_link}.tar.gz
Source93:     http://ftp.drupal.org/files/projects/local_menu-%{V_module_local_menu}.tar.gz
Source94:     http://ftp.drupal.org/files/projects/logging_alerts-%{V_module_logging_alerts}.tar.gz
Source95:     http://ftp.drupal.org/files/projects/login_destination-%{V_module_login_destination}.tar.gz
Source96:     http://ftp.drupal.org/files/projects/markitup-%{V_module_markitup}.tar.gz
Source97:     http://ftp.drupal.org/files/projects/marksmarty-%{V_module_marksmarty}.tar.gz
Source98:     http://ftp.drupal.org/files/projects/menu_breadcrumb-%{V_module_menu_breadcrumb}.tar.gz
Source99:     http://ftp.drupal.org/files/projects/menutree-%{V_module_menutree}.tar.gz
Source100:    http://ftp.drupal.org/files/projects/modr8-%{V_module_modr8}.tar.gz
Source101:    http://ftp.drupal.org/files/projects/multisite_manager-%{V_module_multisite_manager}.tar.gz
Source102:    http://ftp.drupal.org/files/projects/multisite_search-%{V_module_multisite_search}.tar.gz
Source103:    http://ftp.drupal.org/files/projects/nice_menus-%{V_module_nice_menus}.tar.gz
Source104:    http://ftp.drupal.org/files/projects/nicedit-%{V_module_nicedit}.tar.gz
Source105:    http://ftp.drupal.org/files/projects/node_clone-%{V_module_node_clone}.tar.gz
Source106:    http://ftp.drupal.org/files/projects/node_privacy_byrole-%{V_module_node_privacy_byrole}.tar.gz
Source107:    http://ftp.drupal.org/files/projects/nodeauthor-%{V_module_nodeauthor}.tar.gz
Source108:    http://ftp.drupal.org/files/projects/nodehierarchy-%{V_module_nodehierarchy}.tar.gz
Source109:    http://ftp.drupal.org/files/projects/nodeupdates-%{V_module_nodeupdates}.tar.gz
Source110:    http://ftp.drupal.org/files/projects/pagestyle-%{V_module_pagestyle}.tar.gz
Source111:    http://ftp.drupal.org/files/projects/pathauto-%{V_module_pathauto}.tar.gz
Source112:    http://ftp.drupal.org/files/projects/pathfilter-%{V_module_pathfilter}.tar.gz
Source113:    http://ftp.drupal.org/files/projects/persistent_login-%{V_module_persistent_login}.tar.gz
Source114:    http://ftp.drupal.org/files/projects/pingback-%{V_module_pingback}.tar.gz
Source115:    http://ftp.drupal.org/files/projects/pngfix-%{V_module_pngfix}.tar.gz
Source116:    http://ftp.drupal.org/files/projects/popups-%{V_module_popups}.tar.gz
Source117:    http://ftp.drupal.org/files/projects/porterstemmer-%{V_module_porterstemmer}.tar.gz
Source118:    http://ftp.drupal.org/files/projects/print-%{V_module_print}.tar.gz
Source119:    http://ftp.drupal.org/files/projects/protected_node-%{V_module_protected_node}.tar.gz
Source120:    http://ftp.drupal.org/files/projects/qamodules-%{V_module_qamodules}.tar.gz
Source121:    http://ftp.drupal.org/files/projects/quotes-%{V_module_quotes}.tar.gz
Source122:    http://ftp.drupal.org/files/projects/recent_changes-%{V_module_recent_changes}.tar.gz
Source123:    http://ftp.drupal.org/files/projects/rest_server-%{V_module_rest_server}.tar.gz
Source124:    http://ftp.drupal.org/files/projects/revisiontags-%{V_module_revisiontags}.tar.gz
Source125:    http://ftp.drupal.org/files/projects/scheduler-%{V_module_scheduler}.tar.gz
Source126:    http://ftp.drupal.org/files/projects/schema-%{V_module_schema}.tar.gz
Source127:    http://ftp.drupal.org/files/projects/search404-%{V_module_search404}.tar.gz
Source128:    http://ftp.drupal.org/files/projects/sections-%{V_module_sections}.tar.gz
Source129:    http://ftp.drupal.org/files/projects/services-%{V_module_services}.tar.gz
Source130:    http://ftp.drupal.org/files/projects/shadowbox-%{V_module_shadowbox}.tar.gz
Source131:    http://ftp.drupal.org/files/projects/shoutbox-%{V_module_shoutbox}.tar.gz
Source132:    http://ftp.drupal.org/files/projects/simplefeed-%{V_module_simplefeed}.tar.gz
Source133:    http://ftp.drupal.org/files/projects/slideshow_creator-%{V_module_slideshow_creator}.tar.gz
Source134:    http://ftp.drupal.org/files/projects/splash-%{V_module_splash}.tar.gz
Source135:    http://ftp.drupal.org/files/projects/stringoverrides-%{V_module_stringoverrides}.tar.gz
Source136:    http://ftp.drupal.org/files/projects/subscriptions-%{V_module_subscriptions}.tar.gz
Source137:    http://ftp.drupal.org/files/projects/supernav-%{V_module_supernav}.tar.gz
Source138:    http://ftp.drupal.org/files/projects/switchtheme-%{V_module_switchtheme}.tar.gz
Source139:    http://ftp.drupal.org/files/projects/table_altrow-%{V_module_table_altrow}.tar.gz
Source140:    http://ftp.drupal.org/files/projects/tablemanager-%{V_module_tablemanager}.tar.gz
Source141:    http://ftp.drupal.org/files/projects/tabs-%{V_module_tabs}.tar.gz
Source142:    http://ftp.drupal.org/files/projects/tableofcontents-%{V_module_tableofcontents}.tar.gz
Source143:    http://ftp.drupal.org/files/projects/taxonomy_browser-%{V_module_taxonomy_browser}.tar.gz
Source144:    http://ftp.drupal.org/files/projects/taxonomy_delegate-%{V_module_taxonomy_delegate}.tar.gz
Source145:    http://ftp.drupal.org/files/projects/tac_lite-%{V_module_taxonomy_lite}.tar.gz
Source146:    http://ftp.drupal.org/files/projects/taxonomy_manager-%{V_module_taxonomy_manager}.tar.gz
Source147:    http://ftp.drupal.org/files/projects/taxonomy_vtn-%{V_module_taxonomy_vtn}.tar.gz
Source148:    http://ftp.drupal.org/files/projects/teleport-%{V_module_teleport}.tar.gz
Source149:    http://ftp.drupal.org/files/projects/textsize-%{V_module_textsize}.tar.gz
Source150:    http://ftp.drupal.org/files/projects/texy-%{V_module_texy}.tar.gz
Source151:    http://ftp.drupal.org/files/projects/themebuilder-%{V_module_themebuilder}.tar.gz
Source152:    http://ftp.drupal.org/files/projects/themesettingsapi-%{V_module_themesettingsapi}.tar.gz
Source153:    http://ftp.drupal.org/files/projects/tinymce-%{V_module_tinymce}.tar.gz
Source154:    http://ftp.drupal.org/files/projects/tinytinymce-%{V_module_tinytinymce}.tar.gz
Source155:    http://ftp.drupal.org/files/projects/token-%{V_module_token}.tar.gz
Source156:    http://ftp.drupal.org/files/projects/trackback-%{V_module_trackback}.tar.gz
Source157:    http://ftp.drupal.org/files/projects/trash-%{V_module_trash}.tar.gz
Source158:    http://ftp.drupal.org/files/projects/twikifilter-%{V_module_twikifilter}.tar.gz
Source159:    http://ftp.drupal.org/files/projects/upload_image-%{V_module_upload_image}.tar.gz
Source160:    http://ftp.drupal.org/files/projects/util-%{V_module_util}.tar.gz
Source161:    http://ftp.drupal.org/files/projects/views-%{V_module_views}.tar.gz
Source162:    http://ftp.drupal.org/files/projects/virtual_site-%{V_module_virtual_site}.tar.gz
Source163:    http://ftp.drupal.org/files/projects/vocabindex-%{V_module_vocabindex}.tar.gz
Source164:    http://ftp.drupal.org/files/projects/votingapi-%{V_module_votingapi}.tar.gz
Source165:    http://ftp.drupal.org/files/projects/weather-%{V_module_weather}.tar.gz
Source166:    http://ftp.drupal.org/files/projects/wishlist-%{V_module_wishlist}.tar.gz
Source167:    http://ftp.drupal.org/files/projects/wysiwyg-%{V_module_wysiwyg}.tar.gz
Source168:    http://ftp.drupal.org/files/projects/wysiwyg_filter-%{V_module_wysiwyg_filter}.tar.gz
Source169:    http://ftp.drupal.org/files/projects/xmlcontent-%{V_module_xmlcontent}.tar.gz
Source170:    http://ftp.drupal.org/files/projects/xmlsitemap-%{V_module_xmlsitemap}.tar.gz
Source171:    http://ftp.drupal.org/files/projects/xstandard-%{V_module_xstandard}.tar.gz
Source172:    http://ftp.drupal.org/files/projects/yui-%{V_module_yui}.tar.gz
Source173:    http://ftp.drupal.org/files/projects/yui_calendar-%{V_module_yui_calendar}.tar.gz
Source174:    http://ftp.drupal.org/files/projects/yui_editor-%{V_module_yui_editor}.tar.gz
Source175:    http://ftp.drupal.org/files/projects/yuimenu-%{V_module_yuimenu}.tar.gz
Source176:    http://ftp.drupal.org/files/projects/zeitgeist-%{V_module_zeitgeist}.tar.gz
Source200:    http://ftp.drupal.org/files/projects/alek_2_0-%{V_theme_alek_2_0}.tar.gz
Source201:    http://ftp.drupal.org/files/projects/amadou-%{V_theme_amadou}.tar.gz
Source202:    http://ftp.drupal.org/files/projects/barlow-%{V_theme_barlow}.tar.gz
Source203:    http://ftp.drupal.org/files/projects/barron-%{V_theme_barron}.tar.gz
Source204:    http://ftp.drupal.org/files/projects/bluebreeze-%{V_theme_bluebreeze}.tar.gz
Source205:    http://ftp.drupal.org/files/projects/deco-%{V_theme_deco}.tar.gz
Source206:    http://ftp.drupal.org/files/projects/framework-%{V_theme_framework}.tar.gz
Source207:    http://ftp.drupal.org/files/projects/fourseasons-%{V_theme_fourseasons}.tar.gz
Source208:    http://ftp.drupal.org/files/projects/nista-%{V_theme_nista}.tar.gz
Source209:    http://ftp.drupal.org/files/projects/sky-%{V_theme_sky}.tar.gz
Source210:    http://ftp.drupal.org/files/projects/zen-%{V_theme_zen}.tar.gz
Source300:    http://jqueryjs.googlecode.com/files/jquery-%{V_aux_jquery}.pack.js
Source301:    http://switch.dl.sourceforge.net/fckeditor/FCKeditor_%{V_aux_fckeditor}.tar.gz
Source302:    http://switch.dl.sourceforge.net/geshi/GeSHi-%{V_aux_geshi}.tar.gz
Source303:    http://simplepie.org/downloads/simplepie_%{V_aux_simplepie}.zip
Source304:    http://switch.dl.sourceforge.net/tinymce/tinymce_%{V_aux_tinymce}.zip
Source305:    http://switch.dl.sourceforge.net/dompdf/dompdf-%{V_aux_dompdf}.tar.gz
Source306:    http://michaeljackson.googlecode.com/files/shadowbox-%{V_aux_shadowbox}-code.zip
Source307:    http://www.tmtdigital.com/system/files/dashplayer_v%{V_aux_dashplayer}.zip
Source400:    drupal-setup.sh
Source401:    drupal-cron.sh
Source402:    drupal-apache.conf
Source403:    rc.drupal
Patch0:       drupal.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, infozip
PreReq:       OpenPKG, openpkg >= 20060823
PreReq:       pcre, pcre::with_utf8
PreReq:       apache
PreReq:       apache-php
PreReq:       apache-php::with_ctype = yes
PreReq:       apache-php::with_gd = yes
PreReq:       apache-php::with_mbstring = yes
PreReq:       apache-php::with_session = yes
PreReq:       apache-php::with_mm = yes
PreReq:       apache-php::with_pcre = yes
PreReq:       apache-php::with_xml = yes
PreReq:       apache-php::with_xslt = yes
PreReq:       apache-php::with_sendmail = yes
%if "%{with_mysql}" == "yes"
PreReq:       apache-php::with_mysql = yes
%endif
%if "%{with_pgsql}" == "yes"
PreReq:       apache-php::with_pgsql = yes
%endif
%if "%{with_dcron}" == "yes"
PreReq:       dcron
%endif
PreReq:       MTA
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
        url       = http://ftp.drupal.org/files/projects/
        regex     = drupal-(6\.\d+)\.tar\.gz
    }
    prog drupal:module_acl = {
        version   = %{V_module_acl}
        url       = http://ftp.drupal.org/files/projects/
        regex     = acl-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_activemenu = {
        version   = %{V_module_activemenu}
        url       = http://ftp.drupal.org/files/projects/
        regex     = activemenu-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_activitystream = {
        version   = %{V_module_activitystream}
        url       = http://ftp.drupal.org/files/projects/
        regex     = activitystream-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_adminrole = {
        version   = %{V_module_adminrole}
        url       = http://ftp.drupal.org/files/projects/
        regex     = adminrole-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_akismet = {
        version   = %{V_module_akismet}
        url       = http://ftp.drupal.org/files/projects/
        regex     = akismet-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_ajax = {
        version   = %{V_module_ajax}
        url       = http://ftp.drupal.org/files/projects/
        regex     = ajax-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_alt_login = {
        version   = %{V_module_alt_login}
        url       = http://ftp.drupal.org/files/projects/
        regex     = alt_login-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_archive = {
        version   = %{V_module_archive}
        url       = http://ftp.drupal.org/files/projects/
        regex     = archive-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_atom = {
        version   = %{V_module_atom}
        url       = http://ftp.drupal.org/files/projects/
        regex     = atom-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_autologout = {
        version   = %{V_module_autologout}
        url       = http://ftp.drupal.org/files/projects/
        regex     = autologout-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_avatar_selection = {
        version   = %{V_module_avatar_selection}
        url       = http://ftp.drupal.org/files/projects/
        regex     = avatar_selection-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_backlinks = {
        version   = %{V_module_backlinks}
        url       = http://ftp.drupal.org/files/projects/
        regex     = backlinks-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_backup_migrate = {
        version   = %{V_module_backup_migrate}
        url       = http://ftp.drupal.org/files/projects/
        regex     = backup_migrate-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_biblio = {
        version   = %{V_module_biblio}
        url       = http://ftp.drupal.org/files/projects/
        regex     = biblio-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_captcha = {
        version   = %{V_module_captcha}
        url       = http://ftp.drupal.org/files/projects/
        regex     = captcha-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_captcha_pack = {
        version   = %{V_module_captcha_pack}
        url       = http://ftp.drupal.org/files/projects/
        regex     = captcha_pack-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_cck = {
        version   = %{V_module_cck}
        url       = http://ftp.drupal.org/files/projects/
        regex     = cck-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_cck_blocks = {
        version   = %{V_module_cck_blocks}
        url       = http://ftp.drupal.org/files/projects/
        regex     = cck_blocks-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_cck_fieldgroup_tabs = {
        version   = %{V_module_cck_fieldgroup_tabs}
        url       = http://ftp.drupal.org/files/projects/
        regex     = cck_fieldgroup_tabs-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_citation_filter = {
        version   = %{V_module_citation_filter}
        url       = http://ftp.drupal.org/files/projects/
        regex     = citation_filter-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_clickpath = {
        version   = %{V_module_clickpath}
        url       = http://ftp.drupal.org/files/projects/
        regex     = clickpath-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_codefilter = {
        version   = %{V_module_codefilter}
        url       = http://ftp.drupal.org/files/projects/
        regex     = codefilter-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_collapsiblock = {
        version   = %{V_module_collapsiblock}
        url       = http://ftp.drupal.org/files/projects/
        regex     = collapsiblock-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_comment_subject = {
        version   = %{V_module_comment_subject}
        url       = http://ftp.drupal.org/files/projects/
        regex     = comment_subject-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_comment_subscribe = {
        version   = %{V_module_comment_subscribe}
        url       = http://ftp.drupal.org/files/projects/
        regex     = comment_subscribe-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_condition = {
        version   = %{V_module_condition}
        url       = http://ftp.drupal.org/files/projects/
        regex     = condition-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_contemplate = {
        version   = %{V_module_contemplate}
        url       = http://ftp.drupal.org/files/projects/
        regex     = contemplate-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_countdowntimer = {
        version   = %{V_module_countdowntimer}
        url       = http://ftp.drupal.org/files/projects/
        regex     = countdowntimer-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_css_injector = {
        version   = %{V_module_css_injector}
        url       = http://ftp.drupal.org/files/projects/
        regex     = css_injector-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_custom_breadcrumbs = {
        version   = %{V_module_custom_breadcrumbs}
        url       = http://ftp.drupal.org/files/projects/
        regex     = custom_breadcrumbs-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_customfilter = {
        version   = %{V_module_customfilter}
        url       = http://ftp.drupal.org/files/projects/
        regex     = customfilter-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_daily = {
        version   = %{V_module_daily}
        url       = http://ftp.drupal.org/files/projects/
        regex     = daily-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_dashplayer = {
        version   = %{V_module_dashplayer}
        url       = http://ftp.drupal.org/files/projects/
        regex     = dashplayer-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_devel = {
        version   = %{V_module_devel}
        url       = http://ftp.drupal.org/files/projects/
        regex     = devel-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_dhtml_menu = {
        version   = %{V_module_dhtml_menu}
        url       = http://ftp.drupal.org/files/projects/
        regex     = dhtml_menu-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_diff = {
        version   = %{V_module_diff}
        url       = http://ftp.drupal.org/files/projects/
        regex     = diff-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_dir_listing = {
        version   = %{V_module_dir_listing}
        url       = http://ftp.drupal.org/files/projects/
        regex     = dir_listing-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_download_count = {
        version   = %{V_module_download_count}
        url       = http://ftp.drupal.org/files/projects/
        regex     = download_count-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_email_registration = {
        version   = %{V_module_email_registration}
        url       = http://ftp.drupal.org/files/projects/
        regex     = email_registration-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_epublish = {
        version   = %{V_module_epublish}
        url       = http://ftp.drupal.org/files/projects/
        regex     = epublish-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_event = {
        version   = %{V_module_event}
        url       = http://ftp.drupal.org/files/projects/
        regex     = event-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_exhibit = {
        version   = %{V_module_exhibit}
        url       = http://ftp.drupal.org/files/projects/
        regex     = exhibit-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_extlink = {
        version   = %{V_module_extlink}
        url       = http://ftp.drupal.org/files/projects/
        regex     = extlink-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_faq = {
        version   = %{V_module_faq}
        url       = http://ftp.drupal.org/files/projects/
        regex     = faq-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_faq_ask = {
        version   = %{V_module_faq_ask}
        url       = http://ftp.drupal.org/files/projects/
        regex     = faq_ask-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_fasttoggle = {
        version   = %{V_module_fasttoggle}
        url       = http://ftp.drupal.org/files/projects/
        regex     = fasttoggle-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_fckeditor = {
        version   = %{V_module_fckeditor}
        url       = http://ftp.drupal.org/files/projects/
        regex     = fckeditor-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_feature = {
        version   = %{V_module_feature}
        url       = http://ftp.drupal.org/files/projects/
        regex     = feature-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_feedapi = {
        version   = %{V_module_feedapi}
        url       = http://ftp.drupal.org/files/projects/
        regex     = feedapi-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_filebrowser = {
        version   = %{V_module_filebrowser}
        url       = http://ftp.drupal.org/files/projects/
        regex     = filebrowser-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_fileframework = {
        version   = %{V_module_fileframework}
        url       = http://ftp.drupal.org/files/projects/
        regex     = fileframework-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_fivestar = {
        version   = %{V_module_fivestar}
        url       = http://ftp.drupal.org/files/projects/
        regex     = fivestar-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_flag_content = {
        version   = %{V_module_flag_content}
        url       = http://ftp.drupal.org/files/projects/
        regex     = flag_content-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_flash_gallery = {
        version   = %{V_module_flash_gallery}
        url       = http://ftp.drupal.org/files/projects/
        regex     = flash_gallery-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_flashnode = {
        version   = %{V_module_flashnode}
        url       = http://ftp.drupal.org/files/projects/
        regex     = flashnode-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_flashvideo = {
        version   = %{V_module_flashvideo}
        url       = http://ftp.drupal.org/files/projects/
        regex     = flashvideo-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_flexifilter = {
        version   = %{V_module_flexifilter}
        url       = http://ftp.drupal.org/files/projects/
        regex     = flexifilter-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_flexifilter_cite = {
        version   = %{V_module_flexifilter_cite}
        url       = http://ftp.drupal.org/files/projects/
        regex     = flexifilter_cite-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_footermap = {
        version   = %{V_module_footermap}
        url       = http://ftp.drupal.org/files/projects/
        regex     = footermap-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_footnotes = {
        version   = %{V_module_footnotes}
        url       = http://ftp.drupal.org/files/projects/
        regex     = footnotes-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_forum_access = {
        version   = %{V_module_forum_access}
        url       = http://ftp.drupal.org/files/projects/
        regex     = forum_access-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_forumthread = {
        version   = %{V_module_forumthread}
        url       = http://ftp.drupal.org/files/projects/
        regex     = forumthread-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_freelinking = {
        version   = %{V_module_freelinking}
        url       = http://ftp.drupal.org/files/projects/
        regex     = freelinking-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_front = {
        version   = %{V_module_front}
        url       = http://ftp.drupal.org/files/projects/
        regex     = front-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_g2 = {
        version   = %{V_module_g2}
        url       = http://ftp.drupal.org/files/projects/
        regex     = g2-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_geshifilter = {
        version   = %{V_module_geshifilter}
        url       = http://ftp.drupal.org/files/projects/
        regex     = geshifilter-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_globalredirect = {
        version   = %{V_module_globalredirect}
        url       = http://ftp.drupal.org/files/projects/
        regex     = globalredirect-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_glossary = {
        version   = %{V_module_glossary}
        url       = http://ftp.drupal.org/files/projects/
        regex     = glossary-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_gotwo = {
        version   = %{V_module_gotwo}
        url       = http://ftp.drupal.org/files/projects/
        regex     = gotwo-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_headerimage = {
        version   = %{V_module_headerimage}
        url       = http://ftp.drupal.org/files/projects/
        regex     = headerimage-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_helpers = {
        version   = %{V_module_helpers}
        url       = http://ftp.drupal.org/files/projects/
        regex     = helpers-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_htmlawed = {
        version   = %{V_module_htmlawed}
        url       = http://ftp.drupal.org/files/projects/
        regex     = htm[lL]awed-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_http_action = {
        version   = %{V_module_http_action}
        url       = http://ftp.drupal.org/files/projects/
        regex     = http_action-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_httpauth = {
        version   = %{V_module_httpauth}
        url       = http://ftp.drupal.org/files/projects/
        regex     = httpauth-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_i18n = {
        version   = %{V_module_i18n}
        url       = http://ftp.drupal.org/files/projects/
        regex     = i18n-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_iconizer = {
        version   = %{V_module_iconizer}
        url       = http://ftp.drupal.org/files/projects/
        regex     = iconizer-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_image = {
        version   = %{V_module_image}
        url       = http://ftp.drupal.org/files/projects/
        regex     = image-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_image_caption = {
        version   = %{V_module_image_caption}
        url       = http://ftp.drupal.org/files/projects/
        regex     = image_caption-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_imce = {
        version   = %{V_module_imce}
        url       = http://ftp.drupal.org/files/projects/
        regex     = imce-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_imceimage = {
        version   = %{V_module_imceimage}
        url       = http://ftp.drupal.org/files/projects/
        regex     = imceimage-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_img_assist = {
        version   = %{V_module_img_assist}
        url       = http://ftp.drupal.org/files/projects/
        regex     = img_assist-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_img_filter = {
        version   = %{V_module_img_filter}
        url       = http://ftp.drupal.org/files/projects/
        regex     = img_filter-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_int_meta = {
        version   = %{V_module_int_meta}
        url       = http://ftp.drupal.org/files/projects/
        regex     = int_meta-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_jquery_plugin = {
        version   = %{V_module_jquery_plugin}
        url       = http://ftp.drupal.org/files/projects/
        regex     = jquery_plugin-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_jscrollpane = {
        version   = %{V_module_jscrollpane}
        url       = http://ftp.drupal.org/files/projects/
        regex     = jscrollpane-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_jsmath = {
        version   = %{V_module_jsmath}
        url       = http://ftp.drupal.org/files/projects/
        regex     = jsmath-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_jstools = {
        version   = %{V_module_jstools}
        url       = http://ftp.drupal.org/files/projects/
        regex     = jstools-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_jtooltips = {
        version   = %{V_module_jtooltips}
        url       = http://ftp.drupal.org/files/projects/
        regex     = jtooltips-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_jq_maphilight = {
        version   = %{V_module_jq_maphilight}
        url       = http://ftp.drupal.org/files/projects/
        regex     = jq_maphilight-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_jump = {
        version   = %{V_module_jump}
        url       = http://ftp.drupal.org/files/projects/
        regex     = jump-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_lightbox2 = {
        version   = %{V_module_lightbox2}
        url       = http://ftp.drupal.org/files/projects/
        regex     = lightbox2-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_link = {
        version   = %{V_module_link}
        url       = http://ftp.drupal.org/files/projects/
        regex     = link-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_local_menu = {
        version   = %{V_module_local_menu}
        url       = http://ftp.drupal.org/files/projects/
        regex     = local_menu-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_logging_alerts = {
        version   = %{V_module_logging_alerts}
        url       = http://ftp.drupal.org/files/projects/
        regex     = logging_alerts-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_login_destination = {
        version   = %{V_module_login_destination}
        url       = http://ftp.drupal.org/files/projects/
        regex     = login_destination-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_markitup = {
        version   = %{V_module_markitup}
        url       = http://ftp.drupal.org/files/projects/
        regex     = markitup-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_marksmarty = {
        version   = %{V_module_marksmarty}
        url       = http://ftp.drupal.org/files/projects/
        regex     = marksmarty-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_menu_breadcrumb = {
        version   = %{V_module_menu_breadcrumb}
        url       = http://ftp.drupal.org/files/projects/
        regex     = menu_breadcrumb-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_menutree = {
        version   = %{V_module_menutree}
        url       = http://ftp.drupal.org/files/projects/
        regex     = menutree-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_modr8 = {
        version   = %{V_module_modr8}
        url       = http://ftp.drupal.org/files/projects/
        regex     = modr8-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_multisite_manager = {
        version   = %{V_module_multisite_manager}
        url       = http://ftp.drupal.org/files/projects/
        regex     = multisite_manager-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_multisite_search = {
        version   = %{V_module_multisite_search}
        url       = http://ftp.drupal.org/files/projects/
        regex     = multisite_search-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_nice_menus = {
        version   = %{V_module_nice_menus}
        url       = http://ftp.drupal.org/files/projects/
        regex     = nice_menus-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_nicedit = {
        version   = %{V_module_nicedit}
        url       = http://ftp.drupal.org/files/projects/
        regex     = nicedit-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_node_clone = {
        version   = %{V_module_node_clone}
        url       = http://ftp.drupal.org/files/projects/
        regex     = node_clone-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_node_privacy_byrole = {
        version   = %{V_module_node_privacy_byrole}
        url       = http://ftp.drupal.org/files/projects/
        regex     = node_privacy_byrole-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_nodeauthor = {
        version   = %{V_module_nodeauthor}
        url       = http://ftp.drupal.org/files/projects/
        regex     = nodeauthor-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_nodehierarchy = {
        version   = %{V_module_nodehierarchy}
        url       = http://ftp.drupal.org/files/projects/
        regex     = nodehierarchy-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_nodeupdates = {
        version   = %{V_module_nodeupdates}
        url       = http://ftp.drupal.org/files/projects/
        regex     = nodeupdates-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_pagestyle = {
        version   = %{V_module_pagestyle}
        url       = http://ftp.drupal.org/files/projects/
        regex     = pagestyle-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_pathauto = {
        version   = %{V_module_pathauto}
        url       = http://ftp.drupal.org/files/projects/
        regex     = pathauto-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_pathfilter = {
        version   = %{V_module_pathfilter}
        url       = http://ftp.drupal.org/files/projects/
        regex     = pathfilter-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_persistent_login = {
        version   = %{V_module_persistent_login}
        url       = http://ftp.drupal.org/files/projects/
        regex     = persistent_login-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_pingback = {
        version   = %{V_module_pingback}
        url       = http://ftp.drupal.org/files/projects/
        regex     = pingback-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_pngfix = {
        version   = %{V_module_pngfix}
        url       = http://ftp.drupal.org/files/projects/
        regex     = pngfix-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_popups = {
        version   = %{V_module_popups}
        url       = http://ftp.drupal.org/files/projects/
        regex     = popups-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_porterstemmer = {
        version   = %{V_module_porterstemmer}
        url       = http://ftp.drupal.org/files/projects/
        regex     = porterstemmer-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_print = {
        version   = %{V_module_print}
        url       = http://ftp.drupal.org/files/projects/
        regex     = print-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_protected_node = {
        version   = %{V_module_protected_node}
        url       = http://ftp.drupal.org/files/projects/
        regex     = protected_node-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_qamodules = {
        version   = %{V_module_qamodules}
        url       = http://ftp.drupal.org/files/projects/
        regex     = qamodules-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_quotes = {
        version   = %{V_module_quotes}
        url       = http://ftp.drupal.org/files/projects/
        regex     = quotes-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_recent_changes = {
        version   = %{V_module_recent_changes}
        url       = http://ftp.drupal.org/files/projects/
        regex     = recent_changes-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_rest_server = {
        version   = %{V_module_rest_server}
        url       = http://ftp.drupal.org/files/projects/
        regex     = rest_server-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_revisiontags = {
        version   = %{V_module_revisiontags}
        url       = http://ftp.drupal.org/files/projects/
        regex     = revisiontags-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_scheduler = {
        version   = %{V_module_scheduler}
        url       = http://ftp.drupal.org/files/projects/
        regex     = scheduler-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_schema = {
        version   = %{V_module_schema}
        url       = http://ftp.drupal.org/files/projects/
        regex     = schema-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_search404 = {
        version   = %{V_module_search404}
        url       = http://ftp.drupal.org/files/projects/
        regex     = search404-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_sections = {
        version   = %{V_module_sections}
        url       = http://ftp.drupal.org/files/projects/
        regex     = sections-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_services = {
        version   = %{V_module_services}
        url       = http://ftp.drupal.org/files/projects/
        regex     = services-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_shadowbox = {
        version   = %{V_module_shadowbox}
        url       = http://ftp.drupal.org/files/projects/
        regex     = shadowbox-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_shoutbox = {
        version   = %{V_module_shoutbox}
        url       = http://ftp.drupal.org/files/projects/
        regex     = shoutbox-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_simplefeed = {
        version   = %{V_module_simplefeed}
        url       = http://ftp.drupal.org/files/projects/
        regex     = simplefeed-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_slideshow_creator = {
        version   = %{V_module_slideshow_creator}
        url       = http://ftp.drupal.org/files/projects/
        regex     = slideshow_creator-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_splash = {
        version   = %{V_module_splash}
        url       = http://ftp.drupal.org/files/projects/
        regex     = splash-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_stringoverrides = {
        version   = %{V_module_stringoverrides}
        url       = http://ftp.drupal.org/files/projects/
        regex     = stringoverrides-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_subscriptions = {
        version   = %{V_module_subscriptions}
        url       = http://ftp.drupal.org/files/projects/
        regex     = subscriptions-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_supernav = {
        version   = %{V_module_supernav}
        url       = http://ftp.drupal.org/files/projects/
        regex     = supernav-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_switchtheme = {
        version   = %{V_module_switchtheme}
        url       = http://ftp.drupal.org/files/projects/
        regex     = switchtheme-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_table_altrow = {
        version   = %{V_module_table_altrow}
        url       = http://ftp.drupal.org/files/projects/
        regex     = table_altrow-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_tablemanager = {
        version   = %{V_module_tablemanager}
        url       = http://ftp.drupal.org/files/projects/
        regex     = tablemanager-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_tableofcontents = {
        version   = %{V_module_tableofcontents}
        url       = http://ftp.drupal.org/files/projects/
        regex     = tableofcontents-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_tabs = {
        version   = %{V_module_tabs}
        url       = http://ftp.drupal.org/files/projects/
        regex     = tabs-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_taxonomy_browser = {
        version   = %{V_module_taxonomy_browser}
        url       = http://ftp.drupal.org/files/projects/
        regex     = taxonomy_browser-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_taxonomy_delegate = {
        version   = %{V_module_taxonomy_delegate}
        url       = http://ftp.drupal.org/files/projects/
        regex     = taxonomy_delegate-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_taxonomy_lite = {
        version   = %{V_module_taxonomy_lite}
        url       = http://ftp.drupal.org/files/projects/
        regex     = taxonomy_lite-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_taxonomy_manager = {
        version   = %{V_module_taxonomy_manager}
        url       = http://ftp.drupal.org/files/projects/
        regex     = taxonomy_manager-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_taxonomy_vtn = {
        version   = %{V_module_taxonomy_vtn}
        url       = http://ftp.drupal.org/files/projects/
        regex     = taxonomy_vtn-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_teleport = {
        version   = %{V_module_teleport}
        url       = http://ftp.drupal.org/files/projects/
        regex     = teleport-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_textsize = {
        version   = %{V_module_textsize}
        url       = http://ftp.drupal.org/files/projects/
        regex     = textsize-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_texy = {
        version   = %{V_module_texy}
        url       = http://ftp.drupal.org/files/projects/
        regex     = texy-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_themebuilder = {
        version   = %{V_module_themebuilder}
        url       = http://ftp.drupal.org/files/projects/
        regex     = themebuilder-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_themesettingsapi = {
        version   = %{V_module_themesettingsapi}
        url       = http://ftp.drupal.org/files/projects/
        regex     = themesettingsapi-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_tinymce = {
        version   = %{V_module_tinymce}
        url       = http://ftp.drupal.org/files/projects/
        regex     = tinymce-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_tinytinymce = {
        version   = %{V_module_tinytinymce}
        url       = http://ftp.drupal.org/files/projects/
        regex     = tinytinymce-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_token = {
        version   = %{V_module_token}
        url       = http://ftp.drupal.org/files/projects/
        regex     = token-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_trackback = {
        version   = %{V_module_trackback}
        url       = http://ftp.drupal.org/files/projects/
        regex     = trackback-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_trash = {
        version   = %{V_module_trash}
        url       = http://ftp.drupal.org/files/projects/
        regex     = trash-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_twikifilter = {
        version   = %{V_module_twikifilter}
        url       = http://ftp.drupal.org/files/projects/
        regex     = twikifilter-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_upload_image = {
        version   = %{V_module_upload_image}
        url       = http://ftp.drupal.org/files/projects/
        regex     = upload_image-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_util = {
        version   = %{V_module_util}
        url       = http://ftp.drupal.org/files/projects/
        regex     = util-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_views = {
        version   = %{V_module_views}
        url       = http://ftp.drupal.org/files/projects/
        regex     = views-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_virtual_site = {
        version   = %{V_module_virtual_site}
        url       = http://ftp.drupal.org/files/projects/
        regex     = virtual_site-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_vocabindex = {
        version   = %{V_module_vocabindex}
        url       = http://ftp.drupal.org/files/projects/
        regex     = vocabindex-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_votingapi = {
        version   = %{V_module_votingapi}
        url       = http://ftp.drupal.org/files/projects/
        regex     = votingapi-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_weather = {
        version   = %{V_module_weather}
        url       = http://ftp.drupal.org/files/projects/
        regex     = weather-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_wishlist = {
        version   = %{V_module_wishlist}
        url       = http://ftp.drupal.org/files/projects/
        regex     = wishlist-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_wysiwyg = {
        version   = %{V_module_wysiwyg}
        url       = http://ftp.drupal.org/files/projects/
        regex     = wysiwyg-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_wysiwyg_filter = {
        version   = %{V_module_wysiwyg_filter}
        url       = http://ftp.drupal.org/files/projects/
        regex     = wysiwyg_filter-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_xmlcontent = {
        version   = %{V_module_xmlcontent}
        url       = http://ftp.drupal.org/files/projects/
        regex     = xmlcontent-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_xmlsitemap = {
        version   = %{V_module_xmlsitemap}
        url       = http://ftp.drupal.org/files/projects/
        regex     = xmlsitemap-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_xstandard = {
        version   = %{V_module_xstandard}
        url       = http://ftp.drupal.org/files/projects/
        regex     = xstandard-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_yui = {
        version   = %{V_module_yui}
        url       = http://ftp.drupal.org/files/projects/
        regex     = yui-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_yui_calendar = {
        version   = %{V_module_yui_calendar}
        url       = http://ftp.drupal.org/files/projects/
        regex     = yui_calendar-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_yui_editor = {
        version   = %{V_module_yui_editor}
        url       = http://ftp.drupal.org/files/projects/
        regex     = yui_editor-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_yuimenu = {
        version   = %{V_module_yuimenu}
        url       = http://ftp.drupal.org/files/projects/
        regex     = yuimenu-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:module_zeitgeist = {
        version   = %{V_module_zeitgeist}
        url       = http://ftp.drupal.org/files/projects/
        regex     = zeitgeist-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:theme_alek_2_0 = {
        version   = %{V_theme_alek_2_0}
        url       = http://ftp.drupal.org/files/projects/
        regex     = alek_2_0-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:theme_amadou = {
        version   = %{V_theme_amadou}
        url       = http://ftp.drupal.org/files/projects/
        regex     = amadou-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:theme_barlow = {
        version   = %{V_theme_barlow}
        url       = http://ftp.drupal.org/files/projects/
        regex     = barlow-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:theme_barron = {
        version   = %{V_theme_barron}
        url       = http://ftp.drupal.org/files/projects/
        regex     = barron-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:theme_bluebreeze = {
        version   = %{V_theme_bluebreeze}
        url       = http://ftp.drupal.org/files/projects/
        regex     = bluebreeze-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:theme_deco = {
        version   = %{V_theme_deco}
        url       = http://ftp.drupal.org/files/projects/
        regex     = deco-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:theme_framework = {
        version   = %{V_theme_framework}
        url       = http://ftp.drupal.org/files/projects/
        regex     = framework-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:theme_fourseasons = {
        version   = %{V_theme_fourseasons}
        url       = http://ftp.drupal.org/files/projects/
        regex     = fourseasons-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:theme_nista = {
        version   = %{V_theme_nista}
        url       = http://ftp.drupal.org/files/projects/
        regex     = nista-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:theme_sky = {
        version   = %{V_theme_sky}
        url       = http://ftp.drupal.org/files/projects/
        regex     = sky-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:theme_zen = {
        version   = %{V_theme_zen}
        url       = http://ftp.drupal.org/files/projects/
        regex     = zen-(6\.x-\d+(?:\.\d+)+)\.tar\.gz
    }
    prog drupal:aux_fckeditor = {
        version   = %{V_aux_fckeditor}
        url       = http://prdownloads.sourceforge.net/fckeditor/
        regex     = FCKeditor-(__VER__)\.tar\.gz
    }
    prog drupal:aux_geshi = {
        version   = %{V_aux_geshi}
        url       = http://prdownloads.sourceforge.net/geshi/
        regex     = geshi-(\d+\.\d+(\.\d+)*)\.tar\.gz
    }
    prog drupal:aux_simplepie = {
        version   = %{V_aux_simplepie}
        url       = http://simplepie.org/downloads/?download
        regex     = simplepie-(\d+\.\d+(\.\d+)*)\.zip
    }
    prog drupal:aux_dashplayer = {
        version   = %{V_aux_dashplayer}
        url       = http://www.tmtdigital.com/project/dash_player
        regex     = dashplayer_v(\d+)\.zip
    }

%prep
    #   unpack core distribution
    %setup -q -n drupal-%{version}

    #   create additional sub-trees
    %{l_shtool} mkdir -f -p -m 755 \
        sites/all/modules \
        sites/all/themes

    #   install additional modules
    ( cd sites/all/modules || exit $?
      %{l_tar} xfz %{SOURCE1}
      %{l_tar} xfz %{SOURCE2}
      %{l_tar} xfz %{SOURCE3}
      %{l_tar} xfz %{SOURCE4}
      %{l_tar} xfz %{SOURCE5}
      %{l_tar} xfz %{SOURCE6}
      %{l_tar} xfz %{SOURCE7}
      %{l_tar} xfz %{SOURCE8}
      %{l_tar} xfz %{SOURCE9}
      %{l_tar} xfz %{SOURCE10}
      %{l_tar} xfz %{SOURCE11}
      %{l_tar} xfz %{SOURCE12}
      %{l_tar} xfz %{SOURCE13}
      %{l_tar} xfz %{SOURCE14}
      %{l_tar} xfz %{SOURCE15}
      %{l_tar} xfz %{SOURCE16}
      %{l_tar} xfz %{SOURCE17}
      %{l_tar} xfz %{SOURCE18}
      %{l_tar} xfz %{SOURCE19}
      %{l_tar} xfz %{SOURCE20}
      %{l_tar} xfz %{SOURCE21}
      %{l_tar} xfz %{SOURCE22}
      %{l_tar} xfz %{SOURCE23}
      %{l_tar} xfz %{SOURCE24}
      %{l_tar} xfz %{SOURCE25}
      %{l_tar} xfz %{SOURCE26}
      %{l_tar} xfz %{SOURCE27}
      %{l_tar} xfz %{SOURCE28}
      %{l_tar} xfz %{SOURCE29}
      %{l_tar} xfz %{SOURCE30}
      %{l_tar} xfz %{SOURCE31}
      %{l_tar} xfz %{SOURCE32}
      %{l_tar} xfz %{SOURCE33}
      %{l_tar} xfz %{SOURCE34}
      %{l_tar} xfz %{SOURCE35}
      %{l_tar} xfz %{SOURCE36}
      %{l_tar} xfz %{SOURCE37}
      %{l_tar} xfz %{SOURCE38}
      %{l_tar} xfz %{SOURCE39}
      %{l_tar} xfz %{SOURCE40}
      %{l_tar} xfz %{SOURCE41}
      %{l_tar} xfz %{SOURCE42}
      %{l_tar} xfz %{SOURCE43}
      %{l_tar} xfz %{SOURCE44}
      %{l_tar} xfz %{SOURCE45}
      %{l_tar} xfz %{SOURCE46}
      %{l_tar} xfz %{SOURCE47}
      %{l_tar} xfz %{SOURCE48}
      %{l_tar} xfz %{SOURCE49}
      %{l_tar} xfz %{SOURCE50}
      %{l_tar} xfz %{SOURCE51}
      %{l_tar} xfz %{SOURCE52}
      %{l_tar} xfz %{SOURCE53}
      %{l_tar} xfz %{SOURCE54}
      %{l_tar} xfz %{SOURCE55}
      %{l_tar} xfz %{SOURCE56}
      %{l_tar} xfz %{SOURCE57}
      %{l_tar} xfz %{SOURCE58}
      %{l_tar} xfz %{SOURCE59}
      %{l_tar} xfz %{SOURCE60}
      %{l_tar} xfz %{SOURCE61}
      %{l_tar} xfz %{SOURCE62}
      %{l_tar} xfz %{SOURCE63}
      %{l_tar} xfz %{SOURCE64}
      %{l_tar} xfz %{SOURCE65}
      %{l_tar} xfz %{SOURCE66}
      %{l_tar} xfz %{SOURCE67}
      %{l_tar} xfz %{SOURCE68}
      %{l_tar} xfz %{SOURCE69}
      %{l_tar} xfz %{SOURCE70}
      %{l_tar} xfz %{SOURCE71}
      %{l_tar} xfz %{SOURCE72}
      %{l_tar} xfz %{SOURCE73}
      %{l_tar} xfz %{SOURCE74}
      %{l_tar} xfz %{SOURCE75}
      %{l_tar} xfz %{SOURCE76}
      %{l_tar} xfz %{SOURCE77}
      %{l_tar} xfz %{SOURCE78}
      %{l_tar} xfz %{SOURCE79}
      %{l_tar} xfz %{SOURCE80}
      %{l_tar} xfz %{SOURCE81}
      %{l_tar} xfz %{SOURCE82}
      %{l_tar} xfz %{SOURCE83}
      %{l_tar} xfz %{SOURCE84}
      %{l_tar} xfz %{SOURCE85}
      %{l_tar} xfz %{SOURCE86}
      %{l_tar} xfz %{SOURCE87}
      %{l_tar} xfz %{SOURCE88}
      %{l_tar} xfz %{SOURCE89}
      %{l_tar} xfz %{SOURCE90}
      %{l_tar} xfz %{SOURCE91}
      %{l_tar} xfz %{SOURCE92}
      %{l_tar} xfz %{SOURCE93}
      %{l_tar} xfz %{SOURCE94}
      %{l_tar} xfz %{SOURCE95}
      %{l_tar} xfz %{SOURCE96}
      %{l_tar} xfz %{SOURCE97}
      %{l_tar} xfz %{SOURCE98}
      %{l_tar} xfz %{SOURCE99}
      %{l_tar} xfz %{SOURCE100}
      %{l_tar} xfz %{SOURCE101}
      %{l_tar} xfz %{SOURCE102}
      %{l_tar} xfz %{SOURCE103}
      %{l_tar} xfz %{SOURCE103}
      %{l_tar} xfz %{SOURCE104}
      %{l_tar} xfz %{SOURCE105}
      %{l_tar} xfz %{SOURCE106}
      %{l_tar} xfz %{SOURCE107}
      %{l_tar} xfz %{SOURCE108}
      %{l_tar} xfz %{SOURCE109}
      %{l_tar} xfz %{SOURCE110}
      %{l_tar} xfz %{SOURCE111}
      %{l_tar} xfz %{SOURCE112}
      %{l_tar} xfz %{SOURCE113}
      %{l_tar} xfz %{SOURCE114}
      %{l_tar} xfz %{SOURCE115}
      %{l_tar} xfz %{SOURCE116}
      %{l_tar} xfz %{SOURCE117}
      %{l_tar} xfz %{SOURCE118}
      %{l_tar} xfz %{SOURCE119}
      %{l_tar} xfz %{SOURCE120}
      %{l_tar} xfz %{SOURCE121}
      %{l_tar} xfz %{SOURCE122}
      %{l_tar} xfz %{SOURCE123}
      %{l_tar} xfz %{SOURCE124}
      %{l_tar} xfz %{SOURCE125}
      %{l_tar} xfz %{SOURCE126}
      %{l_tar} xfz %{SOURCE127}
      %{l_tar} xfz %{SOURCE128}
      %{l_tar} xfz %{SOURCE129}
      %{l_tar} xfz %{SOURCE130}
      %{l_tar} xfz %{SOURCE131}
      %{l_tar} xfz %{SOURCE132}
      %{l_tar} xfz %{SOURCE133}
      %{l_tar} xfz %{SOURCE134}
      %{l_tar} xfz %{SOURCE135}
      %{l_tar} xfz %{SOURCE136}
      %{l_tar} xfz %{SOURCE137}
      %{l_tar} xfz %{SOURCE138}
      %{l_tar} xfz %{SOURCE139}
      %{l_tar} xfz %{SOURCE140}
      %{l_tar} xfz %{SOURCE141}
      %{l_tar} xfz %{SOURCE142}
      %{l_tar} xfz %{SOURCE143}
      %{l_tar} xfz %{SOURCE144}
      %{l_tar} xfz %{SOURCE145}
      %{l_tar} xfz %{SOURCE146}
      %{l_tar} xfz %{SOURCE147}
      %{l_tar} xfz %{SOURCE148}
      %{l_tar} xfz %{SOURCE149}
      %{l_tar} xfz %{SOURCE150}
      %{l_tar} xfz %{SOURCE151}
      %{l_tar} xfz %{SOURCE152}
      %{l_tar} xfz %{SOURCE153}
      %{l_tar} xfz %{SOURCE154}
      %{l_tar} xfz %{SOURCE155}
      %{l_tar} xfz %{SOURCE156}
      %{l_tar} xfz %{SOURCE157}
      %{l_tar} xfz %{SOURCE158}
      %{l_tar} xfz %{SOURCE159}
      %{l_tar} xfz %{SOURCE160}
      %{l_tar} xfz %{SOURCE161}
      %{l_tar} xfz %{SOURCE162}
      %{l_tar} xfz %{SOURCE163}
      %{l_tar} xfz %{SOURCE164}
      %{l_tar} xfz %{SOURCE165}
      %{l_tar} xfz %{SOURCE166}
      %{l_tar} xfz %{SOURCE167}
      %{l_tar} xfz %{SOURCE168}
      %{l_tar} xfz %{SOURCE169}
      %{l_tar} xfz %{SOURCE170}
      %{l_tar} xfz %{SOURCE171}
      %{l_tar} xfz %{SOURCE172}
      %{l_tar} xfz %{SOURCE173}
      %{l_tar} xfz %{SOURCE174}
      %{l_tar} xfz %{SOURCE175}
      %{l_tar} xfz %{SOURCE176}
    ) || exit $?

    #   install additional themes
    ( cd sites/all/themes || exit $?
      %{l_tar} xfz %{SOURCE200}
      %{l_tar} xfz %{SOURCE201}
      %{l_tar} xfz %{SOURCE202}
      %{l_tar} xfz %{SOURCE203}
      %{l_tar} xfz %{SOURCE204}
      %{l_tar} xfz %{SOURCE205}
      %{l_tar} xfz %{SOURCE206}
      %{l_tar} xfz %{SOURCE207}
      %{l_tar} xfz %{SOURCE208}
      %{l_tar} xfz %{SOURCE209}
      %{l_tar} xfz %{SOURCE210}
    ) || exit $?

    #   install additional third-party files
    ( cd misc
      cp %{SOURCE300} jquery.js
    ) || exit $?
    ( cd sites/all/modules/fckeditor || exit $?
      %{l_tar} xfz %{SOURCE301}
      chmod -R u+rw .
      chmod -R a+r .
    ) || exit $?
    ( cd sites/all/modules/geshifilter || exit $?
      %{l_tar} xfz %{SOURCE302}
      rm -rf gehsi/docs
      rm -rf gehsi/contrib
    ) || exit $?
    ( cd sites/all/modules/simplefeed || exit $?
      unzip -q -x %{SOURCE303}
      mv "SimplePie %{V_aux_simplepie}/simplepie.inc" .
      rm -rf "SimplePie %{V_aux_simplepie}"
    ) || exit $?
    ( cd sites/all/modules/feedapi || exit $?
      unzip -q -x %{SOURCE303}
      mv "SimplePie %{V_aux_simplepie}/simplepie.inc" parser_simplepie/
      rm -rf "SimplePie %{V_aux_simplepie}"
    ) || exit $?
    ( cd sites/all/modules/tinymce || exit $?
      unzip -q -x %{SOURCE304}
      cp -r ../img_assist/drupalimage tinymce/jscripts/tiny_mce/plugins/
    ) || exit $?
    ( cd sites/all/modules/tinytinymce || exit $?
      unzip -q -x %{SOURCE304}
      mv tinymce-jscripts-tiny_mce-plugins-pagebreak tinymce/jscripts/tiny_mce/plugins/pagebreak
      cp -r ../img_assist/drupalimage tinymce/jscripts/tiny_mce/plugins/
    ) || exit $?
    ( cd sites/all/modules/print || exit $?
      %{l_tar} xfz %{SOURCE305}
      mv dompdf-%{V_aux_dompdf} dompdf
      rm -f dompdf/dompdf.php
      echo "Disallow: /print/" >>../../../../robots.txt
    ) || exit $?
    ( cd sites/all/modules/shadowbox || exit $?
      unzip -q -x %{SOURCE306}
      mv shadowbox-%{V_aux_shadowbox}-code shadowbox
    ) || exit $?
    ( cd sites/all/modules/dashplayer || exit $?
      unzip -q -x %{SOURCE307}
      mv dashplayer_v%{V_aux_dashplayer} dashplayer
    ) || exit $?

    #   apply local patches
    %patch -p0

%build

%install
    #   create installation hierarchy
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/drupal/sites \
        $RPM_BUILD_ROOT%{l_prefix}/share/drupal \
        $RPM_BUILD_ROOT%{l_prefix}/var/drupal/files \
        $RPM_BUILD_ROOT%{l_prefix}/var/drupal/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/drupal/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/drupal/dump \
        $RPM_BUILD_ROOT%{l_prefix}/var/drupal/db

    #   avoid copying unnecessary text files
    find . -name "*.orig" -print | xargs rm -f
    rm -f CHANGELOG.txt COPYRIGHT.txt INSTALL.*.txt INSTALL.txt
    rm -f LICENSE.txt MAINTAINERS.txt UPGRADE.txt
    rm -rf "sites/all/modules/tinytinymce/README IMPORTANT.txt"

    #   install all files (and strip down installation afterwards)
    cp -rp * .htaccess \
        $RPM_BUILD_ROOT%{l_prefix}/share/drupal/

    #   pre-configure settings.php
    %{l_shtool} subst \
%if "%{with_mysql}" == "yes"
        -e 's|^\( *\$db_url\) *=.*$|\1 = "mysql://drupal:drupal@127.0.0.1/drupal";|' \
%endif
%if "%{with_pgsql}" == "yes"
        -e 's|^\( *\$db_url\) *=.*$|\1 = "pgsql://drupal:drupal@127.0.0.1/drupal";|' \
%endif
        $RPM_BUILD_ROOT%{l_prefix}/share/drupal/sites/default/default.settings.php

    #   set data location
    ln -s ../../../../var/drupal/files \
        $RPM_BUILD_ROOT%{l_prefix}/share/drupal/sites/default/files

    #   install run-command script
%if "%{with_dcron}" == "yes"
    l_drupal_cron="no"
%else
    l_drupal_cron="yes"
%endif
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        -e "s;@l_drupal_cron@;$l_drupal_cron;g" \
        %{SOURCE rc.drupal} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install database setup script
%if "%{with_mysql}" == "yes"
    l_dbtype="mysql"
%endif
%if "%{with_pgsql}" == "yes"
    l_dbtype="pgsql"
%endif
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        -e "s;@l_dbtype@;$l_dbtype;g" \
        -e "s;@l_bash@;%{l_bash};g" \
        %{SOURCE drupal-setup.sh} $RPM_BUILD_ROOT%{l_prefix}/sbin/drupal-setup

    #   install crond(8) job script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE drupal-cron.sh} $RPM_BUILD_ROOT%{l_prefix}/sbin/drupal-cron
%if "%{with_dcron}" == "yes"
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/dcron/crontabs
    echo "*/5 * * * * su %{l_rusr} -c %{l_prefix}/sbin/drupal-cron" \
        >$RPM_BUILD_ROOT%{l_prefix}/etc/dcron/crontabs/drupal
%endif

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
        '%config %{l_prefix}/etc/drupal' \
%if "%{with_dcron}" == "yes"
        '%not %dir %{l_prefix}/etc/dcron' \
        '%not %dir %{l_prefix}/etc/dcron/crontabs' \
        '%attr(-,%{l_susr},%{l_mgrp}) %{l_prefix}/etc/dcron/crontabs/drupal' \
%endif
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/share/drupal' \
        '%attr(555,%{l_rusr},%{l_rgrp}) %{l_prefix}/share/drupal/sites/default' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/drupal'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    if [ $1 -eq 1 ]; then
        #   display final hints on initial installation
        ( echo "1. To complete this installation of Drupal please start the RDBMS"
          echo "   and initialize the Drupal database like this:"
%if "%{with_mysql}" == "yes"
          echo "     \$ $RPM_INSTALL_PREFIX/bin/openpkg rc mysql start"
%endif
%if "%{with_pgsql}" == "yes"
          echo "     \$ $RPM_INSTALL_PREFIX/bin/openpkg rc postgresql start"
%endif
          echo "     \$ $RPM_INSTALL_PREFIX/sbin/drupal-setup install"
          echo ""
          echo "2. Now start Drupal by running the command"
          echo "     \$ $RPM_INSTALL_PREFIX/bin/openpkg rc drupal start"
          echo "   and connect with a browser to the URL:"
          echo "     http://127.0.0.1:8080/drupal/install.php"
          echo "   Follow the instructions. On the page \"Database configuration\""
%if "%{with_mysql}" == "yes"
          echo "   use database type \"mysql\", database name \"drupal\", database"
%endif
%if "%{with_pgsql}" == "yes"
          echo "   use database type \"pgsql\", database name \"drupal\", database"
%endif
          echo "   username \"drupal\" and database password \"drupal\". Also create"
          echo "   an account and login. The first account will automatically become"
          echo "   the main administrator account with total control over Drupal."
          echo ""
          echo "3. By default, Drupal runs its own Apache server on IPv4 address"
          echo "   127.0.0.1, TCP port 8080. Please change this by editing the"
          echo "   \"Listen 127.0.0.1:8080\" directive in"
          echo "     $RPM_INSTALL_PREFIX/etc/drupal/drupal-apache.conf"
          echo "   Also do not forget to cp -p"
          echo " $RPM_INSTALL_PREFIX/share/drupal/sites/default/settings.php"
          echo "     $RPM_INSTALL_PREFIX/share/drupal/sites/settings.php"
          echo "   and adjust the \$base_url variable."
          echo ""
          echo "4. Access Drupal via:"
          echo "     http://127.0.0.1:8080/drupal/      (website view)"
          echo "     http://127.0.0.1:8080/drupal/admin (website admin)"
        ) | %{l_rpmtool} msg -b -t notice
    fi
    if [ $1 -eq 2 ]; then
        #   display final hints on update installation
        ( echo "Please perform a Drupal database upgrade by visiting the"
          echo "     http://127.0.0.1:8080/drupal/update.php"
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
        rm -f $RPM_INSTALL_PREFIX/var/drupal/files/* >/dev/null 2>&1 || true
        rm -f $RPM_INSTALL_PREFIX/var/drupal/log/*   >/dev/null 2>&1 || true
        rm -f $RPM_INSTALL_PREFIX/var/drupal/run/*   >/dev/null 2>&1 || true
        rm -f $RPM_INSTALL_PREFIX/var/drupal/dump/*  >/dev/null 2>&1 || true
        rm -f $RPM_INSTALL_PREFIX/var/drupal/db/*    >/dev/null 2>&1 || true
    fi
    exit 0

