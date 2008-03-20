;;
;;  festival-init.scm -- Festival Initialization Procedure (language: Scheme)
;;

;;  server configuration
(set! server_log_file      '@l_prefix@/var/festival/festival.log)
(set! server_port          '12345)
(set! server_access_list   '("localhost\\.example\\.com" "localhost"))
(set! server_deny_list     nil)
(set! server_passwd        nil)
(set_server_safe_functions '(tts_return_to_client tts_text tts_textall Parameter.set tts_textasterisk))

;;  select default voice (given in the Festival priority order)
(set! voice_default 'voice_kal_diphone)
;(set! voice_default 'voice_cmu_us_bdl_arctic_hts)
;(set! voice_default 'voice_cmu_us_jmk_arctic_hts)
;(set! voice_default 'voice_cmu_us_slt_arctic_hts)
;(set! voice_default 'voice_cmu_us_awb_arctic_hts) 
;(set! voice_default 'voice_ked_diphone)
;(set! voice_default 'voice_us1_mbrola)
;(set! voice_default 'voice_us2_mbrola)
;(set! voice_default 'voice_us3_mbrola)

