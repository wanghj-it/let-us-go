"""
《孤岛遗产》剧情数据（最新版，与 web/src/story.json 同步）
由 web/src/story.json 生成：节点、结局、物品、人物与条件/路由判定辅助。
"""

STORY_DATA = {'start': {'id': 'start',
           'title': '雾中码头',
           'text': '三年前，你收到过一封从雾隐岛寄来的信。信很短，只写着：“若我出了事，请替我看一眼这座岛的雾。”落款是秦砚。那时你手上压着三桩案子，把那封信塞进了抽屉最底层。\n'
                   '\n'
                   '上个月，秦砚死了满三年。昨夜，他的父亲秦振海也死在了同一座岛上。今早，秦婉儿的船票和定金摆上了你的书桌。\n'
                   '\n'
                   '码头的木栈道被海雾泡得发软，一脚踩下去，木板便闷声呻吟。两个身影从雾里走出来——左边是抱着骨杖的黑袍老祭司，右边是白大褂、金丝眼镜的林医生。\n'
                   '\n'
                   '他们站定在你面前，像早就知道你要来。',
           'background': 'backgrounds/wharf_fog.png',
           'character': 'characters/detective_serious.png',
           'character_pos': 'center',
           'music': 'music/bgm_mystery.ogg',
           'choices': [{'id': 'follow_priest',
                        'text': '跟老祭司走。',
                        'next_node': 'priest_path',
                        'sound': 'sounds/sfx_choice.ogg'},
                       {'id': 'follow_doctor',
                        'text': '跟林医生走。',
                        'next_node': 'doctor_path',
                        'sound': 'sounds/sfx_choice.ogg'}]},
 'priest_path': {'id': 'priest_path',
                 'title': '古宅之路',
                 'text': '老祭司走在前面，骨杖一下一下点着青石板，回声被雾吞得很短。\n'
                         '\n'
                         '“外乡人，上岛之前，先记住三条。”他没回头，“入夜别开窗，有人喊你别应声，看见穿红衣的人……往亮处走。”\n'
                         '\n'
                         '你问为什么。他终于偏过半张脸，眼窝深得像两口井：“因为秦家的诅咒，又收了一条命。”\n'
                         '\n'
                         '他指了指山坡上那栋被雾缠住的老宅：“三年前，少主秦砚死在里面。昨夜，老爷秦振海也走了。死状，一模一样。”',
                 'background': 'backgrounds/mansion_exterior.png',
                 'character': 'characters/priest_normal.png',
                 'character_pos': 'left',
                 'music': 'music/bgm_ancient.ogg',
                 'choices': [{'id': 'ask_curse',
                              'text': '追问那道诅咒。',
                              'next_node': 'curse_details',
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'ask_last_night',
                              'text': '问昨夜老爷是怎么死的。',
                              'next_node': 'recent_death',
                              'sound': 'sounds/sfx_choice.ogg'}]},
 'doctor_path': {'id': 'doctor_path',
                 'title': '医院实验室',
                 'text': '林知衡的实验室里没有半点雾，只有来苏水和酒精的味道。他反手锁上门，像把你带进了一处同伙的据点。\n'
                         '\n'
                         '“我跟他们不一样。”他推了推眼镜，“三年前我上岛，是想让这里的人别再喝香灰、拜野鬼。结果呢？又死了一个。”\n'
                         '\n'
                         '他把一台老显微镜推到灯下。镜片里，一撮暗绿色的粉末发着幽幽的冷光。\n'
                         '\n'
                         '“这是雾隐草。岛上后山背阴的洞里才有，喝下去，人会在幻觉里把自己憋死。”他抬眼看你，“有人拿它当刀使。秦家那两位，八成也是这么死的。”',
                 'background': 'backgrounds/hospital_lab.png',
                 'character': 'characters/doctor_normal.png',
                 'character_pos': 'right',
                 'music': 'music/bgm_science.ogg',
                 'choices': [{'id': 'ask_toxin',
                              'text': '“这毒从哪来？”',
                              'next_node': 'toxin_analysis',
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'ask_waner',
                              'text': '“先带我去见秦婉儿。”',
                              'next_node': 'waner_intro',
                              'sound': 'sounds/sfx_choice.ogg'}]},
 'toxin_analysis': {'id': 'toxin_analysis',
                    'title': '雾隐草',
                    'text': '“雾隐草只长在后山背阴的洞里，藤蔓遮着洞口，本地人宁可绕路也不进去。”林知衡把玻片收进木盒，“能把它提纯的人，得懂蒸馏，得进得去洞，还得狠得下心。岛上懂这些的，一只手数得过来。”\n'
                            '\n'
                            '他顿了顿，压低声音：“后山那个洞，从渔村往北，看见石壁上一道被藤蔓盖住的石门就是。你要去，别挑涨潮的时候。”\n'
                            '\n'
                            '你把这个位置记在心里。',
                    'background': 'backgrounds/hospital_lab.png',
                    'character': 'characters/doctor_normal.png',
                    'character_pos': 'right',
                    'music': 'music/bgm_investigation.ogg',
                    'choices': [{'id': 'remember_cave',
                                 'text': '记下洞口的位置，动身去古宅。',
                                 'next_node': 'waner_intro',
                                 'effects': {'hidden_flags_add': 'knows_cave'},
                                 'sound': 'sounds/sfx_choice.ogg'}]},
 'curse_details': {'id': 'curse_details',
                   'title': '百年诅咒',
                   'text': '“百年前，秦家先祖私吞了海盗王沉在礁湾的整船金子。海盗王临死前咬破舌头，下了咒——秦家血脉，三代而绝。”\n'
                           '\n'
                           '老祭司的声音低下去，像念悼词：“少主是第三代。三年前子时刚过，他一个人在祭坛里发起疯来，抓着自己的喉咙，说满屋子都是绿色的蝴蝶。等撞开门，人已经凉了。”\n'
                           '\n'
                           '“昨夜，老爷死的时候，也是这个模样。”骨杖在地上重重一顿，“祭坛只有秦家人进得去。这是老祖宗立的规矩，谁也破不了。”',
                   'background': 'backgrounds/mansion_exterior.png',
                   'character': 'characters/priest_normal.png',
                   'character_pos': 'left',
                   'music': 'music/bgm_suspense.ogg',
                   'choices': [{'id': 'ask_last_night2',
                                'text': '问昨夜老爷死时，他在哪里。',
                                'next_node': 'recent_death',
                                'sound': 'sounds/sfx_choice.ogg'},
                               {'id': 'doubt_curse',
                                'text': '“‘诅咒’两个字，你信吗？”',
                                'next_node': 'priest_doubt',
                                'sound': 'sounds/sfx_choice.ogg'}]},
 'priest_doubt': {'id': 'priest_doubt',
                  'title': '祭司的回答',
                  'text': '老祭司看了你很久，嘴角慢慢牵起来，不像笑，像一张旧纸被风掀了一角。\n'
                          '\n'
                          '“信不信，不由我。”他说，“由死的人。”\n'
                          '\n'
                          '他把骨杖往古宅的方向一指，不再开口。你顺着他指的方向望去，雾里的屋檐像一排合拢的牙齿。',
                  'background': 'backgrounds/mansion_exterior.png',
                  'character': 'characters/priest_normal.png',
                  'character_pos': 'left',
                  'music': 'music/bgm_ancient.ogg',
                  'choices': [{'id': 'ask_last_night3',
                               'text': '还是追问一句昨夜的事。',
                               'next_node': 'recent_death',
                               'sound': 'sounds/sfx_choice.ogg'},
                              {'id': 'go_waner',
                               'text': '不再多问，先去古宅。',
                               'next_node': 'waner_intro',
                               'sound': 'sounds/sfx_choice.ogg'}]},
 'recent_death': {'id': 'recent_death',
                  'title': '昨夜的死讯',
                  'text': '“昨夜子时前，老爷还在书房里看账。”老祭司记得很清楚，“是我发现的他。茶还温着，人已经硬在椅子上了，两只眼睛瞪得老大，像看见了什么了不得的东西。”\n'
                          '\n'
                          '他忽然收住话头，补了一句：“子时一过，祭坛那边就没人了。我整晚在正厅守着牌位。”\n'
                          '\n'
                          '你没接话。雾里传来一声很轻的钟响，不知从什么地方敲的。',
                  'background': 'backgrounds/mansion_exterior.png',
                  'character': 'characters/priest_normal.png',
                  'character_pos': 'left',
                  'music': 'music/bgm_suspense.ogg',
                  'choices': [{'id': 'go_waner2',
                               'text': '去古宅见秦婉儿。',
                               'next_node': 'waner_intro',
                               'sound': 'sounds/sfx_choice.ogg'},
                              {'id': 'go_doctor_side',
                               'text': '先绕去医院看看。',
                               'next_node': 'doctor_path',
                               'sound': 'sounds/sfx_choice.ogg'}]},
 'waner_intro': {'id': 'waner_intro',
                 'title': '古宅门前',
                 'text': '秦婉儿站在古宅的台阶上，一身黑裙，手里攥着一串钥匙。她比照片上瘦得多，眼眶红着，眼神却硬。\n'
                         '\n'
                         '“你就是我哥三年前等的人？”她开门见山，“他往你的事务所寄过一封信。你一个字也没回。”\n'
                         '\n'
                         '风把她的裙角吹得贴在腿上。她没有让开门口的路。\n'
                         '\n'
                         '“现在人都死齐了，你倒来了。”',
                 'background': 'backgrounds/mansion_exterior.png',
                 'character': 'characters/waner_normal.png',
                 'character_pos': 'center',
                 'music': 'music/bgm_sad.ogg',
                 'choices': [{'id': 'apologize',
                              'text': '“那封信，是我对不住他。”',
                              'next_node': 'waner_soft',
                              'effects': {'morality': 1, 'hidden_flags_add': 'trust_waner', 'aff_waner': 1},
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'promise',
                              'text': '“我来，是想让死的人有句话可讲。”',
                              'next_node': 'waner_hard',
                              'effects': {'morality': 1},
                              'sound': 'sounds/sfx_choice.ogg'}]},
 'waner_soft': {'id': 'waner_soft',
                'title': '台阶上',
                'text': '她盯着你看了几秒，嘴唇抿了一下。\n'
                        '\n'
                        '“……至少你没编个理由。”\n'
                        '\n'
                        '她侧过身，让开了门口的路。你迈上台阶时，听见她在身后很轻地说了一句：“他以前总说，你是个会来的人。”',
                'background': 'backgrounds/mansion_exterior.png',
                'character': 'characters/waner_normal.png',
                'character_pos': 'center',
                'music': 'music/bgm_sad.ogg',
                'choices': [{'id': 'enter_house',
                             'text': '走进前厅。',
                             'next_node': 'explore_intro',
                             'sound': 'sounds/sfx_choice.ogg'}]},
 'waner_hard': {'id': 'waner_hard',
                'title': '台阶上',
                'text': '“话说得漂亮。”她冷笑了一声，“我哥也总把这种话挂在嘴边。后来呢？没人信他。”\n\n她到底还是侧身让开了路，只是没再看你。',
                'background': 'backgrounds/mansion_exterior.png',
                'character': 'characters/waner_normal.png',
                'character_pos': 'center',
                'music': 'music/bgm_sad.ogg',
                'choices': [{'id': 'enter_house2',
                             'text': '走进前厅。',
                             'next_node': 'explore_intro',
                             'sound': 'sounds/sfx_choice.ogg'}]},
 'explore_intro': {'id': 'explore_intro',
                   'title': '子时之前',
                   'text': '秦婉儿把你让进前厅，烛台上的白烛刚换过。\n'
                           '\n'
                           '“子时一到，家里要给祖宗牌位‘净位’，祭司说那是一个人心思最藏不住的时辰。”她把一张手绘的宅院图推到你面前，“在那之前，岛上能问的人、能查的地方，你自己挑。”\n'
                           '\n'
                           '图上用炭笔标着四处地方：古宅书房、山腰祭坛、山脚医院、海边渔村。她说得明白：岛上值得走的地方不止四处，可子时之前，你只来得及去四处。\n'
                           '\n'
                           '“别让我等太久。”',
                   'background': 'backgrounds/mansion_exterior.png',
                   'character': 'characters/waner_normal.png',
                   'character_pos': 'center',
                   'music': 'music/bgm_tension.ogg',
                   'choices': [{'id': 'start_investigate',
                                'text': '收好图，开始调查。',
                                'next_node': 'explore_hub',
                                'sound': 'sounds/sfx_choice.ogg'}]},
 'explore_hub': {'id': 'explore_hub',
                 'title': '雾中的雾隐岛',
                 'text': '雾在宅院的巷口打旋。你摸了摸口袋里那张旧船票，把剩下的时辰在脑子里排了排。\n\n身后是秦家老宅的灯火，前面是沉在雾里的岛。',
                 'background': 'backgrounds/mansion_exterior.png',
                 'character': None,
                 'character_pos': 'none',
                 'music': 'music/bgm_mystery.ogg',
                 'choices': [{'id': 'go_study',
                              'text': '古宅·书房：秦婉儿在整理遗物',
                              'next_node': 'study_hub',
                              'effects': {'ap': -1, 'hidden_flags_add': 'vis_study'},
                              'show_if': {'not_flag': 'vis_study'},
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'go_altar',
                              'text': '山腰·祭坛：老祭司在换符纸',
                              'next_node': 'altar_hub',
                              'effects': {'ap': -1, 'hidden_flags_add': 'vis_altar'},
                              'show_if': {'not_flag': 'vis_altar'},
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'go_clinic',
                              'text': '山脚·医院：实验室还亮着灯',
                              'next_node': 'clinic_hub',
                              'effects': {'ap': -1, 'hidden_flags_add': 'vis_clinic'},
                              'show_if': {'not_flag': 'vis_clinic'},
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'go_coast',
                              'text': '海边·渔村：老渔民阿海在补网',
                              'next_node': 'coast_attack',
                              'effects': {'ap': -1, 'hidden_flags_add': 'vis_coast'},
                              'show_if': {'not_flag': 'vis_coast'},
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'go_cave',
                              'text': '后山·山洞：石壁上那道藤蔓',
                              'next_node': 'cave_hub',
                              'effects': {'ap': -1, 'hidden_flags_add': 'vis_cave'},
                              'show_if': {'any': [{'has_flag': 'found_cave'}, {'has_flag': 'knows_cave'}],
                                          'not_flag': 'vis_cave'},
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'skip_to_hall',
                              'text': '不再查了，直接去正厅等子时',
                              'next_node': 'gathering_call',
                              'sound': 'sounds/sfx_choice.ogg'}]},
 'return_hub': {'id': 'return_hub',
                'title': '',
                'routes': [{'when': {'max_ap': 0}, 'to': 'gathering_call'}, {'to': 'explore_hub'}]},
 'study_hub': {'id': 'study_hub',
               'title': '书房',
               'text': '书房里点着一盏煤油灯。书桌上摊着半本烧焦的账页，空气里有股纸灰味。\n'
                       '\n'
                       '秦婉儿把哥哥的遗物一件件理进木箱：一支钢笔，一副断了链子的怀表，一本翻卷了边的《航海志》。\n'
                       '\n'
                       '“他走以后，这屋我一天收拾一点。”她没抬头，“你问吧，趁我还说得出口。”',
               'background': 'backgrounds/study_room.png',
               'character': 'characters/waner_normal.png',
               'character_pos': 'center',
               'music': 'music/bgm_sad.ogg',
               'choices': [{'id': 'ask_study_night',
                            'text': '“三年前那一夜，你还记得什么？”',
                            'next_node': 'study_night',
                            'effects': {'hidden_flags_add': 'q_study_night'},
                            'show_if': {'not_flag': 'q_study_night'},
                            'sound': 'sounds/sfx_choice.ogg'},
                           {'id': 'ask_study_letter',
                            'text': '“你哥有留下什么东西吗？”',
                            'next_node': 'study_letter',
                            'effects': {'hidden_flags_add': 'q_study_letter'},
                            'show_if': {'not_flag': 'q_study_letter'},
                            'sound': 'sounds/sfx_choice.ogg'},
                           {'id': 'ask_study_ledger',
                            'text': '“你父亲这阵子在查什么？”',
                            'next_node': 'study_ledger',
                            'effects': {'hidden_flags_add': 'q_study_ledger'},
                            'show_if': {'not_flag': 'q_study_ledger'},
                            'sound': 'sounds/sfx_choice.ogg'},
                           {'id': 'ask_waner_trust',
                            'text': '（她信你）“你哥出事前，还跟谁走得近？”',
                            'next_node': 'waner_trust',
                            'effects': {'hidden_flags_add': 'q_waner_trust'},
                            'show_if': {'min_aff_waner': 2, 'not_flag': 'q_waner_trust'},
                            'sound': 'sounds/sfx_choice.ogg'},
                           {'id': 'leave_study',
                            'text': '离开书房。',
                            'next_node': 'return_hub',
                            'sound': 'sounds/sfx_choice.ogg'}]},
 'study_night': {'id': 'study_night',
                 'title': '三年前的那一夜',
                 'text': '“那天傍晚，祭司说哥哥得去祭坛‘净身’，说他身上沾了外面的浊气。”婉儿的声音很平，平得像在背一段早就背熟的话，“哥哥回来时，手一直在抖。他跟我说，妹妹，屋里好多绿的蝴蝶。”\n'
                         '\n'
                         '“我以为是他说胡话。半夜他没了呼吸，眼睛睁着，嘴角全是白沫。”\n'
                         '\n'
                         '她终于抬头看你：“祭司说是诅咒。我不信。可我一个人，查不动。”',
                 'background': 'backgrounds/study_room.png',
                 'character': 'characters/waner_normal.png',
                 'character_pos': 'center',
                 'music': 'music/bgm_sad.ogg',
                 'choices': [{'id': 'night_care',
                              'text': '在她身边蹲下，声音放轻：“这三年，你一个人守着一座岛。”',
                              'next_node': 'waner_night_care',
                              'effects': {'aff_waner': 1, 'hidden_flags_add': 'waner_medicine'},
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'night_ask',
                              'text': '“他回来之后，还说过什么？哪怕一句胡话。”',
                              'next_node': 'waner_night_ask',
                              'effects': {'hidden_flags_add': 'waner_medicine'},
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'night_doubt',
                              'text': '“你确定他是病死的？这三年，就没别人怀疑过？”',
                              'next_node': 'waner_night_doubt',
                              'effects': {'aff_waner': -1},
                              'sound': 'sounds/sfx_choice.ogg'}]},
 'study_letter': {'id': 'study_letter',
                  'title': '暗格里的信',
                  'text': '在书桌最底下的暗格里，你摸到一只上了锁的小铁盒。秦婉儿从钥匙串里挑出一把最小的，手抖了两下才插进去。\n'
                          '\n'
                          '盒里只有一封信，信纸上有被水渍晕开的墨迹。\n'
                          '\n'
                          '『婉儿：\n'
                          '当你看到这封信时，我可能已不在人世。\n'
                          '我发现了家族的秘密，也发现了更大的阴谋。\n'
                          '祭司、医生、管家……他们都在隐瞒真相。\n'
                          '诅咒是假的，可人心比诅咒更可怕。\n'
                          '如果你能离开，永远不要回来。\n'
                          '——爱你的哥哥』\n'
                          '\n'
                          '婉儿看完，很久没有说话。',
                  'background': 'backgrounds/study_room.png',
                  'character': 'characters/waner_normal.png',
                  'character_pos': 'center',
                  'music': 'music/bgm_sad.ogg',
                  'choices': [{'id': 'letter_keep',
                               'text': '把信按折痕折好，先递还给她看一眼：“能让我带着吗？”',
                               'next_node': 'waner_letter_keep',
                               'effects': {'inventory_add': 'waner_letter', 'aff_waner': 1},
                               'sound': 'sounds/sfx_item_get.ogg'},
                              {'id': 'letter_evidence',
                               'text': '把信装进证物袋，封口按平。',
                               'next_node': 'waner_letter_evidence',
                               'effects': {'inventory_add': 'waner_letter', 'aff_waner': -1},
                               'sound': 'sounds/sfx_item_get.ogg'}]},
 'study_ledger': {'id': 'study_ledger',
                  'title': '对不上的账',
                  'text': '“父亲从上个月开始，每晚都在对账。”婉儿指了指桌上那半本烧焦的账页，“他跟我说，秦伯的账，对不上。三年里每个月都有一笔说不清去向的支出，写的都是‘安神香’。”\n'
                          '\n'
                          '“父亲要找秦伯把账册拿出来。还没等到，人就没了。”\n'
                          '\n'
                          '你捻起一页烧焦的边角，上面残留着两个字：“……付，陈”。',
                  'background': 'backgrounds/study_room.png',
                  'character': 'characters/waner_normal.png',
                  'character_pos': 'center',
                  'music': 'music/bgm_investigation.ogg',
                  'choices': [{'id': 'ledger_butler',
                               'text': '“你父亲和秦伯，为这本账吵过吗？”',
                               'next_node': 'waner_ledger_butler',
                               'effects': {'aff_waner': 1, 'hidden_flags_add': 'ledger_butler'},
                               'sound': 'sounds/sfx_choice.ogg'},
                              {'id': 'ledger_chen',
                               'text': '“这个‘陈’字——岛上谁姓陈？”',
                               'next_node': 'waner_ledger_chen',
                               'effects': {'hidden_flags_add': 'ledger_chen'},
                               'sound': 'sounds/sfx_choice.ogg'}]},
 'altar_hub': {'id': 'altar_hub',
               'title': '山腰祭坛',
               'text': '山腰的祭坛终年点着七盏黑烛。供桌上摆着三牲、符纸和一尊被香火熏黑的神像，香炉里的灰堆得像座小坟。\n'
                       '\n'
                       '老祭司背对着你，正把一沓黄符往柱上贴。\n'
                       '\n'
                       '“外乡人，你身上的味道，祖宗不喜欢。”他没回头，“有话就问，问完就走。”',
               'background': 'backgrounds/temple_altar.png',
               'character': 'characters/priest_normal.png',
               'character_pos': 'center',
               'music': 'music/bgm_ritual.ogg',
               'choices': [{'id': 'ask_altar_curse',
                            'text': '“这道诅咒，到底是怎么来的？”',
                            'next_node': 'altar_curse',
                            'effects': {'hidden_flags_add': 'q_altar_curse'},
                            'show_if': {'not_flag': 'q_altar_curse'},
                            'sound': 'sounds/sfx_choice.ogg'},
                           {'id': 'ask_altar_alibi',
                            'text': '“昨夜子时，你在哪里？”',
                            'next_node': 'altar_alibi',
                            'effects': {'hidden_flags_add': 'q_altar_alibi'},
                            'show_if': {'not_flag': 'q_altar_alibi'},
                            'sound': 'sounds/sfx_choice.ogg'},
                           {'id': 'ask_altar_incense',
                            'text': '“这香炉里烧的是什么？”',
                            'next_node': 'altar_incense',
                            'effects': {'hidden_flags_add': 'q_altar_incense'},
                            'show_if': {'not_flag': 'q_altar_incense'},
                            'sound': 'sounds/sfx_choice.ogg'},
                           {'id': 'ask_altar_ritual',
                            'text': '“听说子时前要净坛？”',
                            'next_node': 'altar_ritual',
                            'effects': {'hidden_flags_add': 'q_altar_ritual'},
                            'show_if': {'not_flag': 'q_altar_ritual'},
                            'sound': 'sounds/sfx_choice.ogg'},
                           {'id': 'ask_priest_trust',
                            'text': '（他信你）“昨夜子时前，你去过正厅吗？”',
                            'next_node': 'priest_trust',
                            'effects': {'hidden_flags_add': 'q_priest_trust'},
                            'show_if': {'min_aff_priest': 2, 'not_flag': 'q_priest_trust'},
                            'sound': 'sounds/sfx_choice.ogg'},
                           {'id': 'leave_altar',
                            'text': '离开祭坛。',
                            'next_node': 'return_hub',
                            'sound': 'sounds/sfx_choice.ogg'}]},
 'altar_curse': {'id': 'altar_curse',
                 'title': '一百年的故事',
                 'text': '老祭司讲了那个你已经听过一半的故事：百年前，秦家先祖把海盗王的整船金子沉进了礁湾；海盗王临死下咒，秦家血脉三代而绝。\n'
                         '\n'
                         '“先祖用这座祭坛压着那道咒。一百年，一代人添一盏灯。”他数着烛火，“到少主，正好是第三代。”\n'
                         '\n'
                         '你顺着他的目光看过去，看见供桌底下的暗格，锁孔被摸得发亮。',
                 'background': 'backgrounds/temple_altar.png',
                 'character': 'characters/priest_normal.png',
                 'character_pos': 'center',
                 'music': 'music/bgm_ritual.ogg',
                 'choices': [{'id': 'curse_care',
                              'text': '“你守这座祭坛，多少年了？”',
                              'next_node': 'altar_curse_care',
                              'effects': {'aff_priest': 1, 'hidden_flags_add': 'priest_doubt'},
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'curse_press',
                              'text': '“这诅咒，是祖宗定的规矩，还是你定的？”',
                              'next_node': 'altar_curse_press',
                              'effects': {'aff_priest': -1},
                              'sound': 'sounds/sfx_choice.ogg'}]},
 'altar_alibi': {'id': 'altar_alibi',
                 'title': '子时的行踪',
                 'text': '“昨夜？”老祭司把最后一张符纸按平，“子时前我在祭坛点长明灯，一炷香没燃尽，就去了正厅。那之后，祭坛里再没进过一个人。”\n'
                         '\n'
                         '他转过身，浑浊的眼睛正对着你：“祭坛的门坎，外姓人跨不进来。你问这个，是想替谁开脱？”',
                 'background': 'backgrounds/temple_altar.png',
                 'character': 'characters/priest_normal.png',
                 'character_pos': 'center',
                 'music': 'music/bgm_suspense.ogg',
                 'choices': [{'id': 'alibi_gap',
                              'text': '“外姓人进不来——那三年前被抬进去的人，怎么进的？”',
                              'next_node': 'altar_alibi_gap',
                              'effects': {'aff_priest': -1, 'hidden_flags_add': 'priest_lied'},
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'alibi_trust',
                              'text': '“你说没人进过祭坛，我信。可香是谁送的？”',
                              'next_node': 'altar_alibi_trust',
                              'effects': {'aff_priest': 1, 'hidden_flags_add': 'priest_incense'},
                              'sound': 'sounds/sfx_choice.ogg'}]},
 'altar_incense': {'id': 'altar_incense',
                   'title': '香炉里的苦味',
                   'text': '你伸手捻起一撮香灰。灰是冷的，凑近鼻尖，却有一缕极淡的苦味钻进来——像杏仁，又比杏仁更冲。\n'
                           '\n'
                           '老祭司贴符的手停了一瞬，只有一瞬。\n'
                           '\n'
                           '“安神香，岛上祖传的方子。”他说，“夜里睡不踏实的人，都烧这个。”',
                   'background': 'backgrounds/temple_altar.png',
                   'character': 'characters/priest_normal.png',
                   'character_pos': 'center',
                   'music': 'music/bgm_tension.ogg',
                   'choices': [{'id': 'incense_butler',
                                'text': '“这香，是秦伯送来的吧？”',
                                'next_node': 'altar_incense_butler',
                                'effects': {'aff_priest': 1, 'hidden_flags_add': 'priest_incense'},
                                'sound': 'sounds/sfx_choice.ogg'},
                               {'id': 'incense_taste',
                                'text': '“苦得像药。你烧了这么多年，没尝过？”',
                                'next_node': 'altar_incense_taste',
                                'effects': {'aff_priest': -1},
                                'sound': 'sounds/sfx_choice.ogg'}]},
 'altar_ritual': {'id': 'altar_ritual',
                  'title': '净坛的邀请',
                  'text': '老祭司果然提起了净坛的事。\n'
                          '\n'
                          '“外乡人要在岛上过夜，得让祖先认一认。”他从供桌下取出一张泛黄的符咒，递到你面前，“拿着这个，跟我念一段，祖宗便不会把你当外人。”\n'
                          '\n'
                          '符纸触手温热。他的目光一直停在你脸上。',
                  'background': 'backgrounds/temple_altar.png',
                  'character': 'characters/priest_normal.png',
                  'character_pos': 'center',
                  'music': 'music/bgm_ritual.ogg',
                  'choices': [{'id': 'accept_ritual',
                               'text': '接过符咒。',
                               'next_node': 'night_ritual',
                               'effects': {'inventory_add': 'protective_talisman', 'aff_priest': 1},
                               'sound': 'sounds/sfx_item_get.ogg'},
                              {'id': 'decline_ritual',
                               'text': '谢过，但不接。',
                               'next_node': 'ritual_refuse',
                               'effects': {'hidden_flags_add': 'refused_ritual', 'aff_priest': -1},
                               'sound': 'sounds/sfx_choice.ogg'}]},
 'night_ritual': {'id': 'night_ritual',
                  'title': '净坛',
                  'text': '烛火无风自斜。老祭司用骨杖蘸了碗里的清水，弹在你额头上，嘴里念着含混的古语。\n'
                          '\n'
                          '火苗忽然全往一个方向倒去，像有人在殿那头吸了一口气。\n'
                          '\n'
                          '“把手伸出来。”他不知什么时候取出一把匕首，塞进你掌心，“握着它念最后一句。祖先才认你。”\n'
                          '\n'
                          '刀刃贴上皮肤，凉得刺骨。',
                  'background': 'backgrounds/temple_altar.png',
                  'character': 'characters/priest_normal.png',
                  'character_pos': 'center',
                  'music': 'music/bgm_ritual_intense.ogg',
                  'choices': [{'id': 'grip_dagger',
                               'text': '握紧匕首。',
                               'next_node': 'dagger_vision',
                               'effects': {'inventory_add': 'bloody_dagger',
                                           'morality': -2,
                                           'hidden_flags_add': 'saw_vision',
                                           'aff_priest': 1},
                               'sound': 'sounds/sfx_dagger.ogg'},
                              {'id': 'put_back',
                               'text': '把匕首放回供桌。',
                               'next_node': 'ritual_withdraw',
                               'effects': {'morality': 1, 'aff_priest': -1},
                               'sound': 'sounds/sfx_choice.ogg'}]},
 'dagger_vision': {'id': 'dagger_vision',
                   'title': '匕首里的幻象',
                   'text': '你握住匕首的那一瞬，满殿的烛火“呼”地绿了。\n'
                           '\n'
                           '你看见一个年轻人被按在供桌上——是秦砚，照片上那双眼睛。他喉咙里发出嗬嗬的声响，四肢抽搐，指甲把供桌抓出了十道白痕。\n'
                           '\n'
                           '三张脸在烛影里晃动。有人捏开他的下颌，把一碗黑汤灌了下去。他挣扎的动作越来越小，最后只剩下那双盯着你的眼睛。\n'
                           '\n'
                           '你猛地回神，匕首还握在手里，刃上凝着一滴早已干透的黑点。',
                   'background': 'backgrounds/temple_altar.png',
                   'character': 'characters/priest_normal.png',
                   'character_pos': 'center',
                   'music': 'music/bgm_vision.ogg',
                   'choices': [{'id': 'back_altar4',
                                'text': '稳住呼吸，回到祭坛。',
                                'next_node': 'altar_hub',
                                'sound': 'sounds/sfx_choice.ogg'}]},
 'ritual_withdraw': {'id': 'ritual_withdraw',
                     'title': '放回供桌',
                     'text': '你把匕首轻轻放回供桌。\n\n老祭司盯着你，眼底那点笑淡了：“心里有鬼的人，才不敢接。”\n\n殿外起了风，烛火晃了晃，又直起来。',
                     'background': 'backgrounds/temple_altar.png',
                     'character': 'characters/priest_normal.png',
                     'character_pos': 'center',
                     'music': 'music/bgm_tension.ogg',
                     'choices': [{'id': 'back_altar5',
                                  'text': '回到祭坛。',
                                  'next_node': 'altar_hub',
                                  'sound': 'sounds/sfx_choice.ogg'}]},
 'ritual_refuse': {'id': 'ritual_refuse',
                   'title': '不接符咒',
                   'text': '你没有接那张符。\n\n老祭司慢慢收回手，把符纸对着烛火烧了，灰烬落进香炉。\n\n“不肯借力的人，”他说，“往往最先被雾吞没。”',
                   'background': 'backgrounds/temple_altar.png',
                   'character': 'characters/priest_normal.png',
                   'character_pos': 'center',
                   'music': 'music/bgm_tension.ogg',
                   'choices': [{'id': 'back_altar6',
                                'text': '转身离开祭坛。',
                                'next_node': 'altar_hub',
                                'sound': 'sounds/sfx_choice.ogg'}]},
 'clinic_hub': {'id': 'clinic_hub',
                'title': '实验室',
                'text': '林知衡的实验室在医院最里头，门牌上“细菌室”三个字掉了漆。桌上摊着一排贴着标签的玻璃片，架子上晾着还没干透的试管。\n'
                        '\n'
                        '他给你搬了把椅子，自己倚着桌沿，双手插在白大褂口袋里。\n'
                        '\n'
                        '“问吧。”他说，“这岛上肯好好听我说话的人不多。”',
                'background': 'backgrounds/hospital_lab.png',
                'character': 'characters/doctor_normal.png',
                'character_pos': 'right',
                'music': 'music/bgm_investigation.ogg',
                'choices': [{'id': 'ask_clinic_records',
                             'text': '“三年前秦砚的病历，还留着吗？”',
                             'next_node': 'clinic_records',
                             'effects': {'hidden_flags_add': 'q_clinic_records'},
                             'show_if': {'not_flag': 'q_clinic_records'},
                             'sound': 'sounds/sfx_choice.ogg'},
                            {'id': 'ask_clinic_toxin',
                             'text': '“你研究了三年，研究出什么了？”',
                             'next_node': 'clinic_toxin',
                             'effects': {'hidden_flags_add': 'q_clinic_toxin'},
                             'show_if': {'not_flag': 'q_clinic_toxin'},
                             'sound': 'sounds/sfx_choice.ogg'},
                            {'id': 'ask_clinic_alibi',
                             'text': '“昨夜子时，你在哪？”',
                             'next_node': 'clinic_alibi',
                             'effects': {'hidden_flags_add': 'q_clinic_alibi'},
                             'show_if': {'not_flag': 'q_clinic_alibi'},
                             'sound': 'sounds/sfx_choice.ogg'},
                            {'id': 'ask_doctor_trust',
                             'text': '（他信你）“那碗药，到底是谁经手的？”',
                             'next_node': 'doctor_trust',
                             'effects': {'hidden_flags_add': 'q_doctor_trust'},
                             'show_if': {'min_aff_doctor': 2, 'not_flag': 'q_doctor_trust'},
                             'sound': 'sounds/sfx_choice.ogg'},
                            {'id': 'leave_clinic',
                             'text': '离开医院。',
                             'next_node': 'return_hub',
                             'sound': 'sounds/sfx_choice.ogg'}]},
 'clinic_records': {'id': 'clinic_records',
                    'title': '三份病历',
                    'text': '林知衡从铁皮柜最底层抽出三份泛黄的病历。\n'
                            '\n'
                            '第一份是三年前的，死亡时间写着“三月初七，丑时”。症状栏里一行字：瞳孔缩至针尖，幻视，躁动，窒息样挣扎，心律紊乱。\n'
                            '\n'
                            '第二份是昨夜的家主。同样的瞳孔，同样的幻视，同样的心律紊乱。\n'
                            '\n'
                            '第三份是空白的死亡证明，只填了一个名字：秦振海。\n'
                            '\n'
                            '“昨夜我去的时候，人已经凉了。这份我补的。”他把三份折好，“我怕有人像三年前那样，把这两个字轻飘飘地盖过去。”',
                    'background': 'backgrounds/hospital_lab.png',
                    'character': 'characters/doctor_normal.png',
                    'character_pos': 'right',
                    'music': 'music/bgm_investigation.ogg',
                    'choices': [{'id': 'records_care',
                                 'text': '“你留了三年，不怕惹祸？”',
                                 'next_node': 'clinic_records_care',
                                 'effects': {'inventory_add': 'medical_records',
                                             'aff_doctor': 1,
                                             'hidden_flags_add': 'doctor_drug'},
                                 'sound': 'sounds/sfx_item_get.ogg'},
                                {'id': 'records_press',
                                 'text': '“第三份是空的——你想留什么后手？”',
                                 'next_node': 'clinic_records_press',
                                 'effects': {'inventory_add': 'medical_records', 'aff_doctor': -1},
                                 'sound': 'sounds/sfx_item_get.ogg'},
                                {'id': 'records_take',
                                 'text': '把三份病历收进怀里。',
                                 'next_node': 'clinic_records_take',
                                 'effects': {'inventory_add': 'medical_records'},
                                 'sound': 'sounds/sfx_item_get.ogg'}]},
 'clinic_toxin': {'id': 'clinic_toxin',
                  'title': '雾隐草',
                  'text': '“雾隐草。”林知衡把一张画得歪歪扭扭的植物图样推到你面前，“岛上后山背阴的洞里才长。我采过几回，每一回都差点跌下崖。”\n'
                          '\n'
                          '“这种草提纯以后，一盅下去，人能自己把自己吓死。”他推了推眼镜，“三年前我就说过这是中毒，没人信。祭司一句‘中了邪’，就把话全堵回去了。”\n'
                          '\n'
                          '“后山那洞口被藤蔓盖着，从渔村往北走，石壁上有一道石门——你要去，别赶上涨潮。”',
                  'background': 'backgrounds/hospital_lab.png',
                  'character': 'characters/doctor_normal.png',
                  'character_pos': 'right',
                  'music': 'music/bgm_science.ogg',
                  'choices': [{'id': 'toxin_why',
                               'text': '“谁让你研究雾隐草的？”',
                               'next_node': 'clinic_toxin_why',
                               'effects': {'hidden_flags_add': 'knows_cave'},
                               'sound': 'sounds/sfx_choice.ogg'},
                              {'id': 'toxin_cave',
                               'text': '“后山那个洞，你进去过几次？”',
                               'next_node': 'clinic_toxin_cave',
                               'effects': {'hidden_flags_add': 'knows_cave'},
                               'sound': 'sounds/sfx_choice.ogg'}]},
 'clinic_alibi': {'id': 'clinic_alibi',
                  'title': '袖口的蜡痕',
                  'text': '“昨夜？”林知衡没有看你，伸手去够桌上的试管，“我整晚都在这里，配药，整理样本，一步没离开。”\n'
                          '\n'
                          '试管夹从你眼前一晃而过。你注意到他的袖口内侧，有一小块暗色的蜡痕，像是蹭上去的，还没干透。\n'
                          '\n'
                          '他发觉你在看，就把手往口袋里拢了拢：“那岛上夜里到处都是蜡烛，蹭脏了也正常。”',
                  'background': 'backgrounds/hospital_lab.png',
                  'character': 'characters/doctor_normal.png',
                  'character_pos': 'right',
                  'music': 'music/bgm_suspense.ogg',
                  'choices': [{'id': 'alibi_probe',
                               'text': '“袖口的蜡，是祭坛的黑蜡吧？”',
                               'next_node': 'clinic_alibi_probe',
                               'effects': {'aff_doctor': -1, 'hidden_flags_add': 'doctor_admit'},
                               'sound': 'sounds/sfx_choice.ogg'},
                              {'id': 'alibi_trust',
                               'text': '“好，我信你。”',
                               'next_node': 'clinic_alibi_trust',
                               'effects': {'aff_doctor': 1, 'hidden_flags_add': 'doctor_admit'},
                               'sound': 'sounds/sfx_choice.ogg'}]},
 'coast_attack': {'id': 'coast_attack',
                  'title': '血色海岸',
                  'text': '渔村很小，几户人家的窗纸被海风吹得直响。你刚拐过礁石，风里忽然夹进一声变了调的呼救。\n'
                          '\n'
                          '老渔民阿海仰面跌在滩涂上，双手撑着往后退，满腿是沙。一个蒙着脸的黑影举着刀，正一步步逼过去。\n'
                          '\n'
                          '听见你的脚步，黑影顿了一下，回头看了你一眼，转身扎进了浓雾。',
                  'background': 'backgrounds/bloody_coast.png',
                  'character': 'characters/fisherman_normal.png',
                  'character_pos': 'center',
                  'music': 'music/bgm_danger.ogg',
                  'choices': [{'id': 'help_ahai',
                               'text': '冲过去扶起阿海。',
                               'next_node': 'coast_help',
                               'effects': {'morality': 2, 'hidden_flags_add': 'saved_ahai'},
                               'sound': 'sounds/sfx_choice.ogg'},
                              {'id': 'chase_shadow',
                               'text': '追那个黑影。',
                               'next_node': 'chase_sequence',
                               'sound': 'sounds/sfx_chase.ogg'}]},
 'coast_help': {'id': 'coast_help',
                'title': '扶起阿海',
                'text': '你冲过去把阿海拽起来。他的手臂被刀尖划开一道口子，血混着沙糊了一片。\n'
                        '\n'
                        '“谢谢你……谢谢你……”他喘得说不出整话，眼睛死死盯着黑影消失的方向，“他、他是来灭口的。因为三年前那晚，我看见过。”\n'
                        '\n'
                        '他忽然抓住你的袖子，指节发白。',
                'background': 'backgrounds/bloody_coast.png',
                'character': 'characters/fisherman_normal.png',
                'character_pos': 'center',
                'music': 'music/bgm_danger.ogg',
                'choices': [{'id': 'listen_ahai',
                             'text': '让他缓口气，听他说下去。',
                             'next_node': 'coast_talk',
                             'sound': 'sounds/sfx_choice.ogg',
                             'effects': {'aff_ahai': 1}}]},
 'chase_sequence': {'id': 'chase_sequence',
                    'title': '雾中追击',
                    'text': '你追进礁石间的窄道。雾里一闪，蒙布的脸朝你侧了一下，那人袖口绣着秦家的家纹。\n'
                            '\n'
                            '他脚步极快，折向山腰方向，在一道被藤蔓遮住的石门前停了半息——石门！\n'
                            '\n'
                            '藤蔓晃了晃，人已经不见了。你追到石门前，闻见里面飘出一线极苦的药味。',
                    'background': 'backgrounds/bloody_coast.png',
                    'character': None,
                    'character_pos': 'none',
                    'music': 'music/bgm_danger.ogg',
                    'choices': [{'id': 'mark_gate',
                                 'text': '记住石门，先回滩上看看阿海。',
                                 'next_node': 'coast_back',
                                 'effects': {'hidden_flags_add': 'found_cave'},
                                 'sound': 'sounds/sfx_chase.ogg'}]},
 'coast_back': {'id': 'coast_back',
                'title': '空了的滩涂',
                'text': '你回到滩上，只剩一串凌乱的脚印通向下游的石阶。\n\n阿海不见了。滩涂上落着半截被踩断的烟杆——他是被谁带走的，还是自己躲了起来，你不知道。\n\n礁石间只有潮水在响。',
                'background': 'backgrounds/bloody_coast.png',
                'character': None,
                'character_pos': 'none',
                'music': 'music/bgm_tension.ogg',
                'choices': [{'id': 'leave_coast1',
                             'text': '不能再耽搁了，去别处。',
                             'next_node': 'return_hub',
                             'sound': 'sounds/sfx_choice.ogg'}]},
 'coast_talk': {'id': 'coast_talk',
                'title': '阿海看见的',
                'text': '阿海蹲在礁石背风的一侧，抖着手卷了根烟，半天没点着。\n'
                        '\n'
                        '“三年前那个雨夜，我收网回来晚。”他盯着海面，“我看见三个人抬着一个人，进了祭坛。一个穿黑袍的，一个穿白褂的，还有一个，提着一盏灯管账的。”\n'
                        '\n'
                        '“我当没看见。第二天就听说少主犯了诅咒，我更不敢张嘴了。”\n'
                        '\n'
                        '他咽了口唾沫：“昨夜，我又看见那个提灯的，往祭坛那边走。”',
                'background': 'backgrounds/bloody_coast.png',
                'character': 'characters/fisherman_normal.png',
                'character_pos': 'center',
                'music': 'music/bgm_ancient.ogg',
                'choices': [{'id': 'ahai_soft',
                             'text': '“换我，我也不敢。你上有老下有小。”',
                             'next_node': 'ahai_reply_soft',
                             'effects': {'aff_ahai': 1},
                             'sound': 'sounds/sfx_choice.ogg'},
                            {'id': 'ahai_hard',
                             'text': '“你知情不报，这三年，也算帮凶。”',
                             'next_node': 'ahai_reply_hard',
                             'effects': {'aff_ahai': -1},
                             'sound': 'sounds/sfx_choice.ogg'},
                            {'id': 'ahai_ask',
                             'text': '“三年前那晚，还有别人在场吗？”',
                             'next_node': 'ahai_reply_ask',
                             'sound': 'sounds/sfx_choice.ogg'}]},
 'coast_record': {'id': 'coast_record',
                  'title': '留声证据',
                  'text': '录音机的齿轮咔哒转起来。阿海盯着它，喉结上下滚了两回，才开了口。\n'
                          '\n'
                          '他从三年前那个雨夜说起：谁提的灯，谁递的刀，谁在洞口望风。说到一半他哽了一下，又接着说下去。\n'
                          '\n'
                          '磁带转到底，“咔”的一声，停了。\n'
                          '\n'
                          '阿海攥住你的手腕：“别让我白冒这个险。”',
                  'background': 'backgrounds/bloody_coast.png',
                  'character': 'characters/fisherman_normal.png',
                  'character_pos': 'center',
                  'music': 'music/bgm_reveal.ogg',
                  'choices': [{'id': 'keep_tape',
                               'text': '把录音机收进怀里。',
                               'next_node': 'return_hub',
                               'effects': {'inventory_add': 'witness_testimony'},
                               'sound': 'sounds/sfx_item_get.ogg'}]},
 'coast_protect': {'id': 'coast_protect',
                   'title': '送他走',
                   'text': '你扶着阿海绕到渔村下游的避风口，那里拴着一条小舢板。\n'
                           '\n'
                           '“天亮前往北划，别回头。”你把身上带的钱全塞进他怀里。\n'
                           '\n'
                           '阿海解绳子的时候，忽然低声说了一句：“他们不是图钱。他们图的是那座坟里的东西。”\n'
                           '\n'
                           '舢板滑进雾里，很快就只剩一点橹声。',
                   'background': 'backgrounds/bloody_coast.png',
                   'character': 'characters/fisherman_normal.png',
                   'character_pos': 'center',
                   'music': 'music/bgm_sad.ogg',
                   'choices': [{'id': 'back_from_coast',
                                'text': '转身回岛上。',
                                'next_node': 'return_hub',
                                'sound': 'sounds/sfx_choice.ogg'}]},
 'cave_hub': {'id': 'cave_hub',
              'title': '后山·山洞',
              'text': '藤蔓后面的洞口比想象中深。走了十几步，眼前豁然一开——一个天然的石室，被人改成了实验室。\n'
                      '\n'
                      '石桌上摆着蒸馏瓶、玻璃管、一盏快烧干的煤油灯。墙角码着几只封口的陶罐，空气里那股苦杏仁味浓得呛人。\n'
                      '\n'
                      '石壁内侧，还藏着一道窄门。',
              'background': 'backgrounds/secret_cave.png',
              'character': None,
              'character_pos': 'none',
              'music': 'music/bgm_discovery.ogg',
              'choices': [{'id': 'read_notes',
                           'text': '翻一翻石桌上的本子。',
                           'next_node': 'cave_notes',
                           'effects': {'hidden_flags_add': 'q_cave_notes'},
                           'show_if': {'not_flag': 'q_cave_notes'},
                           'sound': 'sounds/sfx_page.ogg'},
                          {'id': 'open_door',
                           'text': '推门看看那道窄门后面。',
                           'next_node': 'cave_map',
                           'effects': {'hidden_flags_add': 'q_cave_map'},
                           'show_if': {'not_flag': 'q_cave_map'},
                           'sound': 'sounds/sfx_choice.ogg'},
                          {'id': 'leave_cave',
                           'text': '这里不能久留，离开山洞。',
                           'next_node': 'return_hub',
                           'sound': 'sounds/sfx_choice.ogg'}]},
 'cave_notes': {'id': 'cave_notes',
                'title': '带毒的笔记',
                'text': '石桌抽屉里压着一本硬皮本子。前半本记满了配比和剂量，字迹工整，像个做学问的人。\n'
                        '\n'
                        '最后一页只有一行，笔迹潦草得多，划破了纸背：\n'
                        '\n'
                        '“剂量控制失败，必须销毁所有证据。”\n'
                        '\n'
                        '本子边缘沾着一点淡绿色的粉末。你刚把它揣进怀里，洞口方向就传来脚步踩碎枯枝的声响——不止一个人。',
                'background': 'backgrounds/secret_cave.png',
                'character': None,
                'character_pos': 'none',
                'music': 'music/bgm_tension.ogg',
                'choices': [{'id': 'take_notes',
                             'text': '把本子收进衣袋，退出石室。',
                             'next_node': 'cave_hub',
                             'effects': {'inventory_add': 'experiment_notes'},
                             'sound': 'sounds/sfx_item_get.ogg'}]},
 'cave_map': {'id': 'cave_map',
              'title': '海图上的标记',
              'text': '窄门后是一间巴掌大的暗格。一张卷边发脆的羊皮纸卷在木匣里，边缘有火烧过的焦痕。\n'
                      '\n'
                      '图上画着雾隐岛与环抱的礁湾，一处礁缝被炭笔重重圈住，旁边写着四个字：“潮落可入”。\n'
                      '\n'
                      '这就是海盗王沉了宝船的地方。',
              'background': 'backgrounds/secret_cave.png',
              'character': None,
              'character_pos': 'none',
              'music': 'music/bgm_discovery.ogg',
              'choices': [{'id': 'take_map',
                           'text': '把海图卷好，退出石室。',
                           'next_node': 'cave_hub',
                           'effects': {'inventory_add': 'treasure_map'},
                           'sound': 'sounds/sfx_item_get.ogg'}]},
 'gathering_call': {'id': 'gathering_call',
                    'title': '子时的钟声',
                    'text': '子时的钟声从山腰一道一道滚下来。\n'
                            '\n'
                            '你走进秦家正厅时，门是开着的。烛火把四壁照得通明：老祭司坐在太师椅上闭目捻珠，林知衡站在窗边，管家秦伯垂手立在柱子旁，秦婉儿守在门内，没有走。\n'
                            '\n'
                            '门在你身后合上了。',
                    'background': 'backgrounds/mansion_exterior.png',
                    'character': None,
                    'character_pos': 'none',
                    'music': 'music/bgm_final.ogg',
                    'choices': [{'id': 'open_showdown',
                                 'text': '走到厅中央，把话挑明。',
                                 'next_node': 'showdown_1',
                                 'sound': 'sounds/sfx_choice.ogg'}]},
 'showdown_1': {'id': 'showdown_1',
                'title': '各执一词',
                'text': '三个人，三套说辞。\n'
                        '\n'
                        '老祭司先开口，声音不快不慢：“昨夜子时前，我独自在祭坛点长明灯。祭坛除了秦家人，谁也进不去，更没人进去过。”\n'
                        '\n'
                        '林知衡推了推眼镜：“我昨晚在医院实验室，配药，整理样本，一步没离开。”\n'
                        '\n'
                        '管家秦伯欠了欠身：“老爷的茶是我送的，送完我就回前院对账了。”\n'
                        '\n'
                        '你站在厅中央，盯着他们。窗边，林知衡拢在袖里的手一直没有拿出来，袖口内侧露出一小块暗色的蜡痕。',
                'background': 'backgrounds/mansion_exterior.png',
                'character': None,
                'character_pos': 'none',
                'music': 'music/bgm_final.ogg',
                'choices': [{'id': 'point_doctor_sleeve',
                             'text': '“林医生，把袖口翻出来。”',
                             'next_node': 'showdown_hit',
                             'sound': 'sounds/sfx_accuse.ogg'},
                            {'id': 'press_priest',
                             'text': '“祭司，你说祭坛只有你一个人，敢对祖宗发誓？”',
                             'next_node': 'showdown_miss',
                             'sound': 'sounds/sfx_accuse.ogg'},
                            {'id': 'press_butler',
                             'text': '“秦伯，老爷的茶是你送的。”',
                             'next_node': 'showdown_miss',
                             'sound': 'sounds/sfx_accuse.ogg'}]},
 'showdown_hit': {'id': 'showdown_hit',
                  'title': '袖口的破绽',
                  'text': '林知衡下意识把手往身后藏了半寸——晚了。\n'
                          '\n'
                          '“那是祭坛的黑蜡。”你说，“实验室里，点不出这个颜色。”\n'
                          '\n'
                          '厅里静下来。林知衡的脸色一点点白了。\n'
                          '\n'
                          '“……昨夜我去过祭坛。”他终于开口，声音哑得厉害，“我去送解药。我到的时候，祭坛里只有祭司一个人，供桌上摆着两盏茶。”\n'
                          '\n'
                          '老祭司捻珠的手停住了。\n'
                          '\n'
                          '“你让开。”林知衡猛地转向他，“你告诉我只是‘净身’，你骗我！”',
                  'background': 'backgrounds/mansion_exterior.png',
                  'character': 'characters/doctor_normal.png',
                  'character_pos': 'right',
                  'music': 'music/bgm_tension.ogg',
                  'choices': [{'id': 'press_on',
                               'text': '不给他们喘息的机会，接着逼。',
                               'next_node': 'showdown_2',
                               'sound': 'sounds/sfx_choice.ogg'}]},
 'showdown_miss': {'id': 'showdown_miss',
                   'title': '话被绕开了',
                   'text': '话一出口，厅里的三个人像早就排演过似的，立刻接上了。\n'
                           '\n'
                           '“外甥女，你听见了，他连我夜里点灯都编排。”老祭司叹了口气。\n'
                           '\n'
                           '“医院有灯的开关，我昨夜确实在配药。”林知衡补道。\n'
                           '\n'
                           '“前院的丫头都能给我作证。”管家说。\n'
                           '\n'
                           '三个人互相点着头，把话头绕得密不透风。你意识到自己这一箭射偏了——再绕下去，主动权就没了。',
                   'background': 'backgrounds/mansion_exterior.png',
                   'character': None,
                   'character_pos': 'none',
                   'music': 'music/bgm_tension.ogg',
                   'choices': [{'id': 'try_again',
                                'text': '换个破绽，再试一次。',
                                'next_node': 'showdown_1',
                                'sound': 'sounds/sfx_choice.ogg'},
                               {'id': 'show_evidence',
                                'text': '不等了，把带来的东西全摆出来。',
                                'next_node': 'showdown_2',
                                'sound': 'sounds/sfx_choice.ogg'}]},
 'showdown_2': {'id': 'showdown_2',
                'title': '摊牌',
                'text': '你把手伸进怀里，摸到的每一样东西，都沉甸甸的。\n\n厅里静得能听见烛芯的噼啪声。三个人都在看你的手。',
                'background': 'backgrounds/mansion_exterior.png',
                'character': None,
                'character_pos': 'none',
                'music': 'music/bgm_final.ogg',
                'choices': [{'id': 'play_tape',
                             'text': '按下录音机，让阿海的声音响在厅里。',
                             'next_node': 'all_confess',
                             'show_if': {'has_item': 'witness_testimony'},
                             'sound': 'sounds/sfx_record.ogg'},
                            {'id': 'show_notes',
                             'text': '把实验笔记拍在桌上。',
                             'next_node': 'partial_confess',
                             'show_if': {'has_item': 'experiment_notes'},
                             'sound': 'sounds/sfx_choice.ogg'},
                            {'id': 'show_records',
                             'text': '摊开那两份病历。',
                             'next_node': 'partial_confess',
                             'show_if': {'has_item': 'medical_records'},
                             'sound': 'sounds/sfx_page.ogg'},
                            {'id': 'show_nothing',
                             'text': '什么也没拿出来——你手里的东西，还不够。',
                             'next_node': 'no_proof',
                             'sound': 'sounds/sfx_choice.ogg'}]},
 'all_confess': {'id': 'all_confess',
                 'title': '全盘供认',
                 'text': '录音机的齿轮咔哒转起来。阿海沙哑的声音填满了整个厅：\n'
                         '\n'
                         '“提灯的是管家，递刀的是祭司，那个穿白大褂的，掰开了少主的嘴——”\n'
                         '\n'
                         '最后一句放完，厅里死一样静。管家最先垮了，扶着柱子滑坐下去；林知衡捂住了脸；老祭司手里的念珠“啪”地断了，珠子滚了一地。\n'
                         '\n'
                         '“三年前，少主发现了礁湾里的东西，要告诉老爷。”老祭司盯着地上的珠子，“昨夜，老爷查到了账。”\n'
                         '\n'
                         '秦婉儿站在门口，那封哥哥留下的信被她攥得变了形。她没有哭，只是问了一句：“为什么？”\n'
                         '\n'
                         '没有人回答。',
                 'background': 'backgrounds/mansion_exterior.png',
                 'character': 'characters/waner_normal.png',
                 'character_pos': 'center',
                 'music': 'music/bgm_sad.ogg',
                 'choices': [{'id': 'call_law',
                              'text': '报官。让天亮后第一班船把他们带走。',
                              'next_node': 'justice_ending',
                              'effects': {'morality': 3},
                              'sound': 'sounds/sfx_accuse.ogg'},
                             {'id': 'hand_to_waner',
                              'text': '把决定权交给婉儿——她失去了两个亲人。',
                              'next_node': 'redemption_ending',
                              'effects': {'morality': 1},
                              'sound': 'sounds/sfx_choice.ogg'},
                             {'id': 'go_treasure',
                              'text': '先不报官——趁潮水还没涨，按海图去礁湾。',
                              'next_node': 'treasure_trip',
                              'show_if': {'has_item': 'treasure_map'},
                              'sound': 'sounds/sfx_choice.ogg'}]},
 'partial_confess': {'id': 'partial_confess',
                     'title': '只够证明一半',
                     'text': '笔记和病历摊在桌上，林知衡看了很久，忽然笑了一声，笑得很难看。\n'
                             '\n'
                             '“药是我配的，我认。”他说，“可他们谁也没碰过那一碗。这岛上，死人是不会开口指认的。”\n'
                             '\n'
                             '管家弯了弯腰：“外乡人，查到这里，已经很难得了。”\n'
                             '\n'
                             '老祭司捻着念珠，眼皮都没抬一下。你手里的东西能证明毒，却证明不了是谁端着那碗汤走到了床边。',
                     'background': 'backgrounds/mansion_exterior.png',
                     'character': 'characters/doctor_normal.png',
                     'character_pos': 'right',
                     'music': 'music/bgm_sad.ogg',
                     'choices': [{'id': 'end_here',
                                  'text': '到此为止。天亮就离开这座岛。',
                                  'next_node': 'peaceful_retirement',
                                  'sound': 'sounds/sfx_choice.ogg'},
                                 {'id': 'play_tape_late',
                                  'text': '把录音机按下去。',
                                  'next_node': 'all_confess',
                                  'show_if': {'has_item': 'witness_testimony'},
                                  'sound': 'sounds/sfx_record.ogg'},
                                 {'id': 'go_treasure2',
                                  'text': '离开之前，去海图上圈过的地方看一眼。',
                                  'next_node': 'treasure_trip',
                                  'show_if': {'has_item': 'treasure_map'},
                                  'sound': 'sounds/sfx_choice.ogg'}]},
 'no_proof': {'id': 'no_proof',
              'title': '请出门去',
              'text': '你说了很久。可话说到最后，你手里没能拿出一样让他们同时闭嘴的东西。\n'
                      '\n'
                      '三个人都很有耐心地听着，等你说完，管家才走过来，为你拉开了门。\n'
                      '\n'
                      '“船在码头等着。”他说，“夜里雾大，路上当心。”',
              'background': 'backgrounds/mansion_exterior.png',
              'character': None,
              'character_pos': 'none',
              'music': 'music/bgm_sad.ogg',
              'choices': [{'id': 'walk_out',
                           'text': '走出这道门。',
                           'next_node': 'peaceful_retirement',
                           'sound': 'sounds/sfx_choice.ogg'},
                          {'id': 'go_treasure3',
                           'text': '走之前，去海图上圈过的地方看一眼。',
                           'next_node': 'treasure_trip',
                           'show_if': {'has_item': 'treasure_map'},
                           'sound': 'sounds/sfx_choice.ogg'}]},
 'treasure_trip': {'id': 'treasure_trip',
                   'title': '潮落可入',
                   'text': '潮水正在退。你按着海图上的炭笔印记摸到礁湾，一道被海水泡得发黑的石缝露了出来，仅容一人侧身而过。\n'
                           '\n'
                           '石缝后是一条向下的石阶。越往里走，空气越冷，耳边渐渐能听见水珠滴落的声音——还有别的什么，像有人在很深的地方，轻轻叹了口气。',
                   'background': 'backgrounds/secret_cave.png',
                   'character': None,
                   'character_pos': 'none',
                   'music': 'music/bgm_ghost.ogg',
                   'choices': [{'id': 'go_deeper',
                                'text': '继续往里走。',
                                'next_node': 'treasure_chamber',
                                'sound': 'sounds/sfx_choice.ogg'}]},
 'treasure_chamber': {'id': 'treasure_chamber',
                      'title': '海盗王的宝藏',
                      'text': '石阶尽头，一片金光撞进眼里。\n'
                              '\n'
                              '成箱的金币、金锭、嵌着宝石的器皿，一直堆到石壁半腰。可每一枚金币的纹路里都渗着黑，光看着就让人心口发紧。\n'
                              '\n'
                              '阴影里慢慢立起一个身影——破旧的海盗大衣，半张脸陷在黑暗里。\n'
                              '\n'
                              '“一百年了……”那声音像是从水底浮上来的，“终于又有人找到了这里。”\n'
                              '\n'
                              '“可拿走这屋里任何一样东西的人，都得留下来陪我。”',
                      'background': 'backgrounds/secret_cave.png',
                      'character': 'characters/pirate_ghost.png',
                      'character_pos': 'center',
                      'music': 'music/bgm_ghost.ogg',
                      'choices': [{'id': 'ask_forgiveness',
                                   'text': '躬身行礼：“我来，只是想替这座岛把债还清。”',
                                   'next_node': 'ghost_forgiveness',
                                   'effects': {'morality': 3},
                                   'sound': 'sounds/sfx_choice.ogg'},
                                  {'id': 'take_gold',
                                   'text': '蹲下身，把金币往袋里装。',
                                   'next_node': 'greed_curse',
                                   'effects': {'morality': -5},
                                   'sound': 'sounds/sfx_coin.ogg'}]},
 'ghost_forgiveness': {'id': 'ghost_forgiveness',
                       'title': '诅咒解除',
                       'text': '你没有伸手去碰任何一枚金币。\n'
                               '\n'
                               '“一百年了，这座岛替你守着一句谎。”你说，“放它们走吧。”\n'
                               '\n'
                               '海盗王盯着你，看了很久很久。那张模糊的脸上，有什么东西渐渐松开了。\n'
                               '\n'
                               '“……原来还有人，是空着手来的。”\n'
                               '\n'
                               '他抬手一挥，石室里的金光一点点暗下去，只剩下满地灰尘。那枚停在海底的怀表，忽然“嗒”地跳了一下。\n'
                               '\n'
                               '石阶外，天光正从雾里透进来。',
                       'background': 'backgrounds/ending_hidden.png',
                       'character': 'characters/pirate_ghost.png',
                       'character_pos': 'center',
                       'music': 'music/bgm_ending_hidden.ogg',
                       'ending': 'hidden_ending',
                       'epilogue': [{'when': {'min_aff_waner': 3},
                                     'text': '回程的船上，你摸了摸怀里那封哥哥的信，忽然想起婉儿问你的那句话——“他等过你，你回了吗”。这一次，你算是回了。'},
                                    {'when': {'min_aff_ahai': 3},
                                     'text': '渔村的人说，那夜之后，阿海把藏了三年的渔网全晒了出来，逢人便说，礁湾那边，再也不闹鬼了。'}]},
 'greed_curse': {'id': 'greed_curse',
                 'title': '带不走的金子',
                 'text': '你把金币一枚枚往袋里塞。身后的石阶忽然传来一声闷响。\n'
                         '\n'
                         '石门合上了。\n'
                         '\n'
                         '后来人们说，有个外乡人的船在雾里漂了七天，船上没有人，只有一袋沉得移不动的金子。入夜以后，那艘船的舱底总传出低语，像有人在数钱，数到一半就开始哭。',
                 'background': 'backgrounds/ending_bad.png',
                 'character': None,
                 'character_pos': 'none',
                 'music': 'music/bgm_ending_bad.ogg',
                 'ending': 'bad_ending'},
 'justice_ending': {'id': 'justice_ending',
                    'title': '真相大白',
                    'text': '天亮的时候，第一班船靠了岸。\n'
                            '\n'
                            '三个人被先后带下石阶。老祭司走过你身边时停了停，没看你，只对着雾说了一句：“原来这门，真不是靠咒守住的。”\n'
                            '\n'
                            '林知衡把药箱留在了岛上，箱子最上面压着一张写了一半的解毒方子。\n'
                            '\n'
                            '秦婉儿站在码头上，把哥哥那封信折好，收进贴身的口袋。她替你理了理大衣的领子：“雾要散了。”\n'
                            '\n'
                            '雾隐岛的天，从这一天起，开始亮了。',
                    'background': 'backgrounds/ending_good.png',
                    'character': None,
                    'character_pos': 'none',
                    'music': 'music/bgm_ending_good.ogg',
                    'ending': 'good_ending',
                    'epilogue': [{'when': {'min_aff_waner': 3},
                                  'text': '婉儿把哥哥的信和那本账册并排收进木匣，锁好。“等案子结了，我想把书房收拾出来，留给村里想读书的孩子。”她说这话时没有看你，声音却是稳的。'},
                                 {'when': {'min_aff_doctor': 3},
                                  'text': '林知衡上船前回头望了一眼后山，把一张写满字的解毒方子塞给你：“替我交给省城的药房。这岛上，不该再有第二个人喝错药。”'},
                                 {'when': {'min_aff_priest': 3},
                                  'text': '老祭司被扶下石阶时，把骨杖留在了祭坛门口。他低声对你说：“那本安魂经，我念了四十一年，头一回觉得念错了人。”'},
                                 {'when': {'min_aff_ahai': 3},
                                  'text': '阿海站在渔村口，手里攥着你留给他的那半包烟，冲船挥了很久。他后来对村里人说，头一个肯听他说话的，是个外乡人。'}]},
 'redemption_ending': {'id': 'redemption_ending',
                       'title': '救赎之路',
                       'text': '你合上卷宗，没有让人把他们押上天亮的那班船。\n'
                               '\n'
                               '“给你们一条路。”你说，“把诅咒的谎当众拆了，把解药配出来，把账册交到婉儿手里。做得到，这件事就烂在这间屋子里；做不到，我亲手把你们送出去。”\n'
                               '\n'
                               '老祭司第一个松了口，愿意当众说出诅咒的来历；林知衡说他要留在岛上，用余生把解药配出来；管家沉默了很久，点了头。\n'
                               '\n'
                               '门外，雾还没散。你看着他们：“这一次，谁先开口？”',
                       'background': 'backgrounds/mansion_exterior.png',
                       'character': 'characters/waner_normal.png',
                       'character_pos': 'right',
                       'music': 'music/bgm_sad.ogg',
                       'choices': [{'id': 'stay_and_watch',
                                    'text': '留在这里，等一个结果。',
                                    'next_node': 'rebuild_ending',
                                    'sound': 'sounds/sfx_choice.ogg'}]},
 'rebuild_ending': {'id': 'rebuild_ending',
                    'title': '一年之后',
                    'text': '一年后，你收到一封从雾隐岛寄来的信。\n'
                            '\n'
                            '信里说，祭坛拆了，改成了村里孩子的学堂；安神香不再烧了，换成林知衡配的安神汤，苦是苦，喝了能睡个整觉；管家把账册一笔一笔摊在祠堂里，让全村人过目。\n'
                            '\n'
                            '信的最后，秦婉儿写道：“今年雾散得比往年早。孩子们说，原来山那边是有太阳的。”\n'
                            '\n'
                            '你把信折好，压在桌角。有些债，真的可以不用血来还。',
                    'background': 'backgrounds/ending_medium.png',
                    'character': 'characters/waner_normal.png',
                    'character_pos': 'center',
                    'music': 'music/bgm_hope.ogg',
                    'ending': 'forgiveness_ending',
                    'epilogue': [{'when': {'min_aff_waner': 3},
                                  'text': '信的末尾还有一行小字，是婉儿后添的：“你要是哪天路过，来看看。雾散之后，岛上能看见海。”'},
                                 {'when': {'min_aff_doctor': 3},
                                  'text': '信里夹着一张药方，是林知衡的笔迹。角上注着：安神汤，一日一剂，苦，但管用。'},
                                 {'when': {'min_aff_priest': 3},
                                  'text': '信里说，老祭司搬去学堂看门了。孩子们念书时，他就坐在廊下晒太阳，偶尔教他们认几个字。'},
                                 {'when': {'min_aff_ahai': 3}, 'text': '阿海还是打渔，只是现在收网回来，总爱绕到学堂门口站一会儿，听里面念书。'}]},
 'peaceful_retirement': {'id': 'peaceful_retirement',
                         'title': '潮雾未散',
                         'text': '你离开雾隐岛那天，雾比来时更厚。\n'
                                 '\n'
                                 '船驶出礁湾，你回头看了一眼——那栋老宅只剩一个模糊的轮廓，很快连轮廓也没了。\n'
                                 '\n'
                                 '卷宗里躺着几份彼此印证的证词，却拼不出一个能写进判决书的答案。海风依旧带着海腥味。你知道，总有一天，还会有人敲响你那扇门。',
                         'background': 'backgrounds/ending_medium.png',
                         'character': None,
                         'character_pos': 'none',
                         'music': 'music/bgm_ending_medium.ogg',
                         'ending': 'medium_ending',
                         'epilogue': [{'when': {'min_aff_waner': 3},
                                       'text': '船开之前，婉儿来送过你。她没说什么，只把哥哥那封信塞回你手里：“带着吧。至少这岛上，还有一个人记得你说过的话。”'},
                                      {'when': {'min_aff_doctor': 3},
                                       'text': '林知衡站在医院门口，远远朝你点了点头。你走之后，他的实验室还亮着灯，亮到很晚。'},
                                      {'when': {'min_aff_priest': 3},
                                       'text': '祭坛的方向传来钟声，一声，又一声。老祭司大概还在替谁念着经，只是那声音听上去，比来时老了。'},
                                      {'when': {'min_aff_ahai': 3},
                                       'text': '阿海划着舢板追出礁湾，塞给你一包晒干的鱼：“路上吃。你要再来，我划船接你。”'}]},
 'waner_night_care': {'id': 'waner_night_care',
                      'title': '台阶上的三年',
                      'text': '你在她身边蹲下来。箱子里的怀表停在三点一刻，表链断口磨得发亮。\n'
                              '\n'
                              '婉儿低头看着它，好一会儿才开口。\n'
                              '\n'
                              '“他回来那天夜里，吐过两回。我给他擦脸，他抓住我的手说，林医生给的药太苦了，苦得舌头发麻。”\n'
                              '\n'
                              '她抬起眼，眼眶红着，声音却稳：“我那时候只当他是烧糊涂了。你现在一问，我才想起来——他根本没去林医生那儿拿过药。那药，是谁给他的？”\n'
                              '\n'
                              '她的手在怀表上按了按，像在按住什么。',
                      'background': 'backgrounds/study_room.png',
                      'character': 'characters/waner_normal.png',
                      'character_pos': 'center',
                      'music': 'music/bgm_sad.ogg',
                      'choices': [{'id': 'back_study1',
                                   'text': '“我会查清楚。”回到书房。',
                                   'next_node': 'study_hub',
                                   'sound': 'sounds/sfx_choice.ogg'}]},
 'waner_night_ask': {'id': 'waner_night_ask',
                     'title': '那碗安神汤',
                     'text': '“他说，祭司让他净身之前，先喝了一碗安神汤，是秦伯端来的。”\n'
                             '\n'
                             '婉儿把钢笔放回箱子里，动作很轻，笔帽磕在箱沿上响了一声。\n'
                             '\n'
                             '“我问他汤是什么味道，他说是苦的，苦得发甜。我当时还笑他，药哪有不苦的。”\n'
                             '\n'
                             '她顿了顿，视线落在窗外：“那碗汤，我哥喝得干干净净。碗是我洗的，我亲手洗的。”\n'
                             '\n'
                             '她没再说下去。',
                     'background': 'backgrounds/study_room.png',
                     'character': 'characters/waner_normal.png',
                     'character_pos': 'center',
                     'music': 'music/bgm_sad.ogg',
                     'choices': [{'id': 'back_study1',
                                  'text': '回到书房。',
                                  'next_node': 'study_hub',
                                  'sound': 'sounds/sfx_choice.ogg'}]},
 'waner_night_doubt': {'id': 'waner_night_doubt',
                       'title': '别拿这种话试我',
                       'text': '婉儿的手停在半空，怀表从指间滑回箱子里。\n'
                               '\n'
                               '“你什么意思？”她的声音低下去，“我哥死在我面前，眼睛都没闭上。你现在问我，他是不是病死的？”\n'
                               '\n'
                               '她站起来，背对着你，肩膀绷得很紧：“岛上的人都说秦家遭了咒。我爹不信，查了三年；你倒好，先来问我。”\n'
                               '\n'
                               '“你要查就查，别拿这种话来试我。”',
                       'background': 'backgrounds/study_room.png',
                       'character': 'characters/waner_normal.png',
                       'character_pos': 'center',
                       'music': 'music/bgm_sad.ogg',
                       'choices': [{'id': 'back_study1',
                                    'text': '回到书房。',
                                    'next_node': 'study_hub',
                                    'sound': 'sounds/sfx_choice.ogg'}]},
 'waner_letter_keep': {'id': 'waner_letter_keep',
                       'title': '别弄皱了',
                       'text': '你把信纸按原来的折痕折好，递还给她看了一眼，又收回怀里。\n'
                               '\n'
                               '“能让我带着吗？它可能是唯一能替你哥说话的东西。”\n'
                               '\n'
                               '婉儿看着你收信的手，点了点头：“别弄皱了。这是他留给我的最后一样东西。”\n'
                               '\n'
                               '她转身去理箱子，把钢笔、怀表一件件码好，背影没有先前那么直。\n'
                               '\n'
                               '“我哥信里说，别回来。”她忽然说，“可你还是来了。”',
                       'background': 'backgrounds/study_room.png',
                       'character': 'characters/waner_normal.png',
                       'character_pos': 'center',
                       'music': 'music/bgm_sad.ogg',
                       'choices': [{'id': 'back_study1',
                                    'text': '回到书房。',
                                    'next_node': 'study_hub',
                                    'sound': 'sounds/sfx_choice.ogg'}]},
 'waner_letter_evidence': {'id': 'waner_letter_evidence',
                           'title': '证物袋',
                           'text': '你把信纸装进证物袋，封口按平，袋口发出很轻的一声响。\n'
                                   '\n'
                                   '婉儿盯着那只袋子，嘴唇动了动：“在我哥的遗物里翻东西，动作倒是利索。”\n'
                                   '\n'
                                   '“这是证物。”你说。\n'
                                   '\n'
                                   '“我知道。”她别过脸，把箱子盖上一半，“你们查案的，都这么说。看完了记得还我。”\n'
                                   '\n'
                                   '屋里只剩煤油灯芯的噼啪声。',
                           'background': 'backgrounds/study_room.png',
                           'character': 'characters/waner_normal.png',
                           'character_pos': 'center',
                           'music': 'music/bgm_sad.ogg',
                           'choices': [{'id': 'back_study1',
                                        'text': '回到书房。',
                                        'next_node': 'study_hub',
                                        'sound': 'sounds/sfx_choice.ogg'}]},
 'waner_ledger_butler': {'id': 'waner_ledger_butler',
                         'title': '摔在桌上的账册',
                         'text': '“吵过。”婉儿想都没想，“上个月，父亲把秦伯叫进书房，摔了一本账册。我隔着门听见父亲说，账是你管的，错不了，错的是人心。”\n'
                                 '\n'
                                 '“秦伯出来的时候，脸白得像纸。第二天，他就把账册全搬去了前院，说放在自己屋里才放心。”\n'
                                 '\n'
                                 '她看着那半本烧焦的账页，声音低了些：“现在想来，他搬走账册没几天，父亲就死了。那本账，现在还在前院他屋里锁着。”',
                         'background': 'backgrounds/study_room.png',
                         'character': 'characters/waner_normal.png',
                         'character_pos': 'center',
                         'music': 'music/bgm_investigation.ogg',
                         'choices': [{'id': 'back_study2',
                                      'text': '回到书房。',
                                      'next_node': 'study_hub',
                                      'sound': 'sounds/sfx_choice.ogg'}]},
 'waner_ledger_chen': {'id': 'waner_ledger_chen',
                       'title': '陈字药箱',
                       'text': '婉儿摇头：“岛上没有姓陈的人家。药铺、米行，都是秦家的远房在管。”\n'
                               '\n'
                               '她想了想，忽然道：“不过小时候听哥哥提过，林医生刚来岛上那年，随身带过一只药箱，箱底刻着一个‘陈’字。他说那是他师父的姓。”\n'
                               '\n'
                               '她自己也愣住了，指尖在烧焦的账页边上停住：“这……算线索吗？我哥那时候还笑，说林医生走到哪儿都带着那只箱子。”',
                       'background': 'backgrounds/study_room.png',
                       'character': 'characters/waner_normal.png',
                       'character_pos': 'center',
                       'music': 'music/bgm_investigation.ogg',
                       'choices': [{'id': 'back_study2',
                                    'text': '回到书房。',
                                    'next_node': 'study_hub',
                                    'sound': 'sounds/sfx_choice.ogg'}]},
 'waner_trust': {'id': 'waner_trust',
                 'title': '姓陈的人',
                 'text': '婉儿走到门边，把书房的门轻轻掩上，回来时没有坐下。\n'
                         '\n'
                         '“有件事，我没跟任何人说过。哥哥出事前半个月，带我去后山看星星。他说，妹妹，如果哪天我不在了，你就去找一个姓陈的人——他欠我一条命。”\n'
                         '\n'
                         '“我问他欠什么，他只说，是很多年前的一桩旧案，那个人心里一直有愧。”\n'
                         '\n'
                         '她看着你，眼睛在灯下很亮：“哥哥说，那个人就在岛上。我查了三年，岛上根本没有姓陈的人家——除了林医生那只旧药箱。”\n'
                         '\n'
                         '她顿了顿：“我告诉你这些，是因为你欠我哥一个回信。别让我后悔。”',
                 'background': 'backgrounds/study_room.png',
                 'character': 'characters/waner_normal.png',
                 'character_pos': 'center',
                 'music': 'music/bgm_sad.ogg',
                 'choices': [{'id': 'back_study1',
                              'text': '“不会。”回到书房。',
                              'next_node': 'study_hub',
                              'effects': {'aff_waner': 1, 'hidden_flags_add': 'waner_ally'},
                              'sound': 'sounds/sfx_choice.ogg'}]},
 'altar_curse_care': {'id': 'altar_curse_care',
                      'title': '四十一年',
                      'text': '老祭司贴符的手停了停，浆糊刷在柱上，慢慢洇开。\n'
                              '\n'
                              '“十六岁接的骨杖，今年五十七。”他没回头，“四十一年，岛上谁家添丁、谁家出殡，都得先来问祖宗。”\n'
                              '\n'
                              '“你问这个做什么？”\n'
                              '\n'
                              '“随便问问。”\n'
                              '\n'
                              '他哼了一声，把最后一张符按平，语气却松了些：“外乡人里，肯问这个的不多。前头来的，都急着问宝藏。”\n'
                              '\n'
                              '他转过身，浑浊的眼睛在你脸上停了一停。',
                      'background': 'backgrounds/temple_altar.png',
                      'character': 'characters/priest_normal.png',
                      'character_pos': 'center',
                      'music': 'music/bgm_ritual.ogg',
                      'choices': [{'id': 'back_altar1',
                                   'text': '回到祭坛。',
                                   'next_node': 'altar_hub',
                                   'sound': 'sounds/sfx_choice.ogg'}]},
 'altar_curse_press': {'id': 'altar_curse_press',
                       'title': '祖宗定的规矩',
                       'text': '老祭司慢慢转过身，骨杖在地上顿了一下，香灰震落。\n'
                               '\n'
                               '“祖宗定的规矩，轮不到我一个看香火的改。”他盯着你，“你这话，在岛上说一次就够了。再说第二次，祖宗不认，我也不会替你说话。”\n'
                               '\n'
                               '殿里的烛火晃了晃，映得神像半明半暗。\n'
                               '\n'
                               '他重新背过身去：“问完就走。祭坛的规矩，不是给你破的。”',
                       'background': 'backgrounds/temple_altar.png',
                       'character': 'characters/priest_normal.png',
                       'character_pos': 'center',
                       'music': 'music/bgm_tension.ogg',
                       'choices': [{'id': 'back_altar1',
                                    'text': '回到祭坛。',
                                    'next_node': 'altar_hub',
                                    'sound': 'sounds/sfx_choice.ogg'}]},
 'altar_alibi_gap': {'id': 'altar_alibi_gap',
                     'title': '三年前抬进去的人',
                     'text': '老祭司捻珠的手慢了一拍，一颗珠子在指间卡住。\n'
                             '\n'
                             '“三年前……”他把念珠拢进掌心，“三年前的事，是秦家自己抬进去的，我拦不住。”\n'
                             '\n'
                             '“你拦不住，还是没拦？”\n'
                             '\n'
                             '他不答，只把骨杖往地上一点，声音沉下来：“祭坛的门槛拦外姓人，拦不住秦家的人。这个理，你还要我讲几遍？”\n'
                             '\n'
                             '他背过身去整理香案，袖口有一小片洗不掉的陈年暗渍。',
                     'background': 'backgrounds/temple_altar.png',
                     'character': 'characters/priest_normal.png',
                     'character_pos': 'center',
                     'music': 'music/bgm_suspense.ogg',
                     'choices': [{'id': 'back_altar2',
                                  'text': '回到祭坛。',
                                  'next_node': 'altar_hub',
                                  'sound': 'sounds/sfx_choice.ogg'}]},
 'altar_alibi_trust': {'id': 'altar_alibi_trust',
                       'title': '灰比往年黑',
                       'text': '“香？”老祭司愣了一下，像没料到你会问这个，“香是秦伯按月送来的，我只管点。”\n'
                               '\n'
                               '他看了你一会儿，语气缓下来，手在香炉边上停了停：“你这么一问，我倒想起来——这一个月的香，烧出来的灰比往年黑。”\n'
                               '\n'
                               '他捻起一点香灰，在指腹上搓开，又默默掸掉。\n'
                               '\n'
                               '“我没往别处想。”他说，“香是秦家供的，还能有错？”\n'
                               '\n'
                               '他没再多说，把骨杖靠回供桌边。',
                       'background': 'backgrounds/temple_altar.png',
                       'character': 'characters/priest_normal.png',
                       'character_pos': 'center',
                       'music': 'music/bgm_ritual.ogg',
                       'choices': [{'id': 'back_altar2',
                                    'text': '回到祭坛。',
                                    'next_node': 'altar_hub',
                                    'sound': 'sounds/sfx_choice.ogg'}]},
 'altar_incense_butler': {'id': 'altar_incense_butler',
                          'title': '苦得不对劲',
                          'text': '老祭司抬了抬眼皮：“香是秦伯送来的。秦家供祭坛，从来都是管家经手。”\n'
                                  '\n'
                                  '“你怀疑香有问题？”\n'
                                  '\n'
                                  '“我什么都没说。”你答。\n'
                                  '\n'
                                  '他沉默了一会儿，抬手把香炉里一截烧塌的香拨正：“……我闻了四十年的香，这几年，是苦得不对劲。”\n'
                                  '\n'
                                  '他很快补了一句：“兴许是换了料。秦家的事，我一个看香火的，不问。”\n'
                                  '\n'
                                  '可他的手还停在香炉边，没有收回去。',
                          'background': 'backgrounds/temple_altar.png',
                          'character': 'characters/priest_normal.png',
                          'character_pos': 'center',
                          'music': 'music/bgm_tension.ogg',
                          'choices': [{'id': 'back_altar3',
                                       'text': '回到祭坛。',
                                       'next_node': 'altar_hub',
                                       'sound': 'sounds/sfx_choice.ogg'}]},
 'altar_incense_taste': {'id': 'altar_incense_taste',
                         'title': '敬神的香',
                         'text': '“尝？”老祭司冷笑一声，骨杖往地上一顿，“敬神的香，是拿来闻的，不是拿来尝的。你这话，跟那些说祖宗是骗子的外乡人一个腔调。”\n'
                                 '\n'
                                 '他把香炉往供桌里侧挪了挪，挡住了你的视线。\n'
                                 '\n'
                                 '“出去打听打听，这岛上四十年，谁动过我的香炉。”\n'
                                 '\n'
                                 '殿里静下来，只剩香灰断裂的细响。',
                         'background': 'backgrounds/temple_altar.png',
                         'character': 'characters/priest_normal.png',
                         'character_pos': 'center',
                         'music': 'music/bgm_tension.ogg',
                         'choices': [{'id': 'back_altar3',
                                      'text': '回到祭坛。',
                                      'next_node': 'altar_hub',
                                      'sound': 'sounds/sfx_choice.ogg'}]},
 'priest_trust': {'id': 'priest_trust',
                  'title': '空药碗',
                  'text': '老祭司朝殿外看了一眼，廊下没人。他走回供桌前，压低声音，像怕被神像听见。\n'
                          '\n'
                          '“昨夜子时前，我确实去了正厅。是秦伯来叫的，说老爷睡了，让我去念一段安魂经。”\n'
                          '\n'
                          '“我进厅的时候，老爷的茶还摆在桌上，没动过。秦伯站在桌边，手里拿着个空药碗。”\n'
                          '\n'
                          '他握紧骨杖，指节泛白：“我当时只当是安神汤。今早听说人没了，我才明白——那碗汤，我念的经，是替谁念的。”\n'
                          '\n'
                          '他闭了闭眼：“这话我要是当着人说出来，这身袍子就穿到头了。”',
                  'background': 'backgrounds/temple_altar.png',
                  'character': 'characters/priest_normal.png',
                  'character_pos': 'center',
                  'music': 'music/bgm_suspense.ogg',
                  'choices': [{'id': 'back_altar4',
                               'text': '“子时之前，我会给你一个开口的机会。”回到祭坛。',
                               'next_node': 'altar_hub',
                               'effects': {'aff_priest': 1, 'hidden_flags_add': 'priest_ally'},
                               'sound': 'sounds/sfx_choice.ogg'}]},
 'clinic_records_care': {'id': 'clinic_records_care',
                         'title': '锁两遍门',
                         'text': '林知衡笑了一下，笑意很淡，镜片后的眼睛没有笑。\n'
                                 '\n'
                                 '“怕。岛上这三年，我每天晚上锁门都要锁两遍。”他把病历推过来，手指在纸角按了按，“可我是医生。三年前我签了‘猝死’，签完就后悔了。”\n'
                                 '\n'
                                 '他压低声音，朝门口瞥了一眼：“还有一件事——三年前那晚，药房有人领走过一瓶安神香，领药单上签的是秦伯的名字。单子我留着，压在抽屉最底下。”\n'
                                 '\n'
                                 '他收回手：“你拿去。放在我这儿，迟早也是一把火。”',
                         'background': 'backgrounds/hospital_lab.png',
                         'character': 'characters/doctor_normal.png',
                         'character_pos': 'right',
                         'music': 'music/bgm_investigation.ogg',
                         'choices': [{'id': 'back_clinic1',
                                      'text': '回到实验室。',
                                      'next_node': 'clinic_hub',
                                      'sound': 'sounds/sfx_choice.ogg'}]},
 'clinic_records_press': {'id': 'clinic_records_press',
                          'title': '不是为了防谁',
                          'text': '林知衡推了推眼镜，镜片后的目光冷下来。\n'
                                  '\n'
                                  '“后手？你查案查惯了，看谁都像留后手。”\n'
                                  '\n'
                                  '他把病历往桌上一放，纸页摊开：“这份病历你拿去。我留着它，是因为我不想再签一次‘猝死’，不是为了防谁。”\n'
                                  '\n'
                                  '他顿了顿，语气缓了些：“第三份空白，是留给下一个死人的。岛上要再死人，至少得有人肯填。”\n'
                                  '\n'
                                  '窗外起风，试管架上的玻璃轻轻碰响。',
                          'background': 'backgrounds/hospital_lab.png',
                          'character': 'characters/doctor_normal.png',
                          'character_pos': 'right',
                          'music': 'music/bgm_investigation.ogg',
                          'choices': [{'id': 'back_clinic1',
                                       'text': '回到实验室。',
                                       'next_node': 'clinic_hub',
                                       'sound': 'sounds/sfx_choice.ogg'}]},
 'clinic_records_take': {'id': 'clinic_records_take',
                         'title': '同一个方子',
                         'text': '你接过三份病历，折好收进怀里。\n'
                                 '\n'
                                 '林知衡看着你收好，点了点头：“看仔细些。第一份和第二份的症状，一个字都不差——这不是病，是同一个方子。”\n'
                                 '\n'
                                 '他拿起桌上那份空白的死亡证明，指尖在上面停了停：“这份我留着。要是我也出事，你记得来这儿找。”\n'
                                 '\n'
                                 '他说得平静，像在交代一件平常事。',
                         'background': 'backgrounds/hospital_lab.png',
                         'character': 'characters/doctor_normal.png',
                         'character_pos': 'right',
                         'music': 'music/bgm_investigation.ogg',
                         'choices': [{'id': 'back_clinic1',
                                      'text': '回到实验室。',
                                      'next_node': 'clinic_hub',
                                      'sound': 'sounds/sfx_choice.ogg'}]},
 'clinic_toxin_why': {'id': 'clinic_toxin_why',
                      'title': '自己不甘心',
                      'text': '“没人让我研究。”林知衡摘下眼镜，用衣角慢慢擦了擦，“是我自己不甘心。三年前我说是中毒，全岛都当我是疯子。”\n'
                              '\n'
                              '他重新戴上眼镜：“我在后山背阴的洞里采到雾隐草，提纯了三年。本来想做出解药，结果先做出了毒——剂量一多，人能自己把自己吓死。”\n'
                              '\n'
                              '他把一张画着洞口的草图推给你，纸边已经磨毛：“要去，别赶上涨潮。涨潮时洞口会进水，退潮才进得去。”\n'
                              '\n'
                              '他补了一句：“我劝你别去。可我知道劝不住。”',
                      'background': 'backgrounds/hospital_lab.png',
                      'character': 'characters/doctor_normal.png',
                      'character_pos': 'right',
                      'music': 'music/bgm_science.ogg',
                      'choices': [{'id': 'back_clinic2',
                                   'text': '回到实验室。',
                                   'next_node': 'clinic_hub',
                                   'sound': 'sounds/sfx_choice.ogg'}]},
 'clinic_toxin_cave': {'id': 'clinic_toxin_cave',
                       'title': '石室里的硬皮本',
                       'text': '“去过五六回。”林知衡说，“洞里有一间石室，石桌上搁着一本硬皮笔记。我翻了两页，手抖得拿不住。”\n'
                               '\n'
                               '“笔记上记的是配比和剂量。最后一页写着一句话——‘剂量控制失败，必须销毁所有证据’。”\n'
                               '\n'
                               '他推了推眼镜，镜片反着灯光：“我没敢拿。拿了，就等于承认我早就知道。”\n'
                               '\n'
                               '他指了指草图上洞口的位置：“洞口在后山背阴处，藤蔓盖着，别赶上涨潮。”\n'
                               '\n'
                               '“你要是拿到了，”他停了停，“别让我看第二遍。”',
                       'background': 'backgrounds/hospital_lab.png',
                       'character': 'characters/doctor_normal.png',
                       'character_pos': 'right',
                       'music': 'music/bgm_science.ogg',
                       'choices': [{'id': 'back_clinic2',
                                    'text': '回到实验室。',
                                    'next_node': 'clinic_hub',
                                    'sound': 'sounds/sfx_choice.ogg'}]},
 'clinic_alibi_probe': {'id': 'clinic_alibi_probe',
                        'title': '是黑蜡',
                        'text': '林知衡的手停在半空，试管夹轻轻磕在桌沿上。\n'
                                '\n'
                                '“你眼睛倒尖。”他把袖口翻出来，那块暗色的蜡痕在灯下泛着哑光，“是黑蜡。昨夜我确实去过祭坛。”\n'
                                '\n'
                                '他吸了口气：“我去送解药。我到的时候，供桌上摆着两盏茶，还有一个人——祭司。”\n'
                                '\n'
                                '他把袖口拢回去，压低了声音：“你最好别现在问我更多。到子时，我当着大家的面说。现在说了，我怕活不到子时。”',
                        'background': 'backgrounds/hospital_lab.png',
                        'character': 'characters/doctor_normal.png',
                        'character_pos': 'right',
                        'music': 'music/bgm_suspense.ogg',
                        'choices': [{'id': 'back_clinic3',
                                     'text': '回到实验室。',
                                     'next_node': 'clinic_hub',
                                     'sound': 'sounds/sfx_choice.ogg'}]},
 'clinic_alibi_trust': {'id': 'clinic_alibi_trust',
                        'title': '到时候拿它说事',
                        'text': '林知衡明显松了口气，肩膀塌下来一点，像绷了很久的弦终于松开。\n'
                                '\n'
                                '“……谢谢。”他沉默片刻，像是下了决心，“其实昨夜我出过门。去祭坛送解药，看见供桌上摆着两盏茶。”\n'
                                '\n'
                                '“我本想瞒过去。可你既然信我，我也不想让你在子时措手不及。”他把袖口翻出来，内侧一块暗色蜡痕，“这是祭坛的黑蜡。到时候，你可以拿它说事。”\n'
                                '\n'
                                '他顿了顿：“到时候，我也会开口。”',
                        'background': 'backgrounds/hospital_lab.png',
                        'character': 'characters/doctor_normal.png',
                        'character_pos': 'right',
                        'music': 'music/bgm_suspense.ogg',
                        'choices': [{'id': 'back_clinic3',
                                     'text': '回到实验室。',
                                     'next_node': 'clinic_hub',
                                     'sound': 'sounds/sfx_choice.ogg'}]},
 'doctor_trust': {'id': 'doctor_trust',
                  'title': '剂量加了一倍',
                  'text': '林知衡走到门边，把实验室的门关上，回来时顺手拉上了窗帘。\n'
                          '\n'
                          '“三年前那碗药，是我配的。可我只配了安神的量。方子交到秦伯手里，他经手送到祭坛。”\n'
                          '\n'
                          '“后来我偷偷验过剩下的药渣——剂量被人加了一倍，加的是雾隐草。”\n'
                          '\n'
                          '他摘下眼镜，揉了揉眉心，声音低下去：“我猜到了，可我不敢说。我怕说了，下一个躺在停尸房里的就是我。”\n'
                          '\n'
                          '他重新戴上眼镜：“我告诉你，不是要你替我出头。是我这三年，夜里没睡过一个整觉。”',
                  'background': 'backgrounds/hospital_lab.png',
                  'character': 'characters/doctor_normal.png',
                  'character_pos': 'right',
                  'music': 'music/bgm_suspense.ogg',
                  'choices': [{'id': 'back_clinic4',
                               'text': '“子时，你只管开口。剩下的我来。”回到实验室。',
                               'next_node': 'clinic_hub',
                               'effects': {'aff_doctor': 1, 'hidden_flags_add': 'doctor_ally'},
                               'sound': 'sounds/sfx_choice.ogg'}]},
 'ahai_reply_soft': {'id': 'ahai_reply_soft',
                     'title': '头一个这么说的',
                     'text': '阿海怔了一下，眼圈忽然红了，手里的烟卷被他捏得变了形。\n'
                             '\n'
                             '“你是头一个这么说的。”他抹了把脸，“岛上的人都当我是疯子，说我看花了眼。我婆娘也劝我，别多嘴，多嘴的人漂在海里。”\n'
                             '\n'
                             '他往你这边凑了凑，声音更低：“那个提灯的，我认得。他走路左脚有点拖，是秦伯。三年前是他，昨夜也是他。”\n'
                             '\n'
                             '他顿了顿，看了一眼海面：“我说了这些，你能不能……别说是从我嘴里出去的。”',
                     'background': 'backgrounds/bloody_coast.png',
                     'character': 'characters/fisherman_normal.png',
                     'character_pos': 'center',
                     'music': 'music/bgm_ancient.ogg',
                     'choices': [{'id': 'go_coast_choice1',
                                  'text': '“你愿意作证吗？”',
                                  'next_node': 'coast_choice',
                                  'effects': {'hidden_flags_add': 'ahai_identify'},
                                  'sound': 'sounds/sfx_choice.ogg'}]},
 'ahai_reply_hard': {'id': 'ahai_reply_hard',
                     'title': '我上有老下有小',
                     'text': '阿海的脸一下子涨红了，脖子上的青筋都鼓起来。\n'
                             '\n'
                             '“帮凶？”他猛地站起来，又因为腿软扶住了礁石，“我上有老下有小！我要张嘴，第二天漂在海上的就是我！”\n'
                             '\n'
                             '他喘了几口气，坐回去，别过脸，声音闷在胸口：“你要问的我都说了。信不信随你。”\n'
                             '\n'
                             '海风把他的话吹散了一半，他低着头，用脚把沙一下一下地往回拨。',
                     'background': 'backgrounds/bloody_coast.png',
                     'character': 'characters/fisherman_normal.png',
                     'character_pos': 'center',
                     'music': 'music/bgm_ancient.ogg',
                     'choices': [{'id': 'go_coast_choice2',
                                  'text': '“那你现在打算怎么办？”',
                                  'next_node': 'coast_choice',
                                  'sound': 'sounds/sfx_choice.ogg'}]},
 'ahai_reply_ask': {'id': 'ahai_reply_ask',
                    'title': '洞口的斗笠人',
                    'text': '阿海皱着眉想了半天，指间的烟一直没点着。\n'
                            '\n'
                            '“还有一个人，守在洞口，戴着斗笠，没看清脸。”他搓了搓手，“那人没动手，就一直站在那儿望风。我走的时候，听见他咳嗽，咳得很厉害，像是个上了年纪的。”\n'
                            '\n'
                            '他摇摇头：“别的我想不起来了。”\n'
                            '\n'
                            '他忽然又补了一句：“那人站得离洞口最近，像是个管事的。当时我就想，这事怕是秦家自己人干的。”',
                    'background': 'backgrounds/bloody_coast.png',
                    'character': 'characters/fisherman_normal.png',
                    'character_pos': 'center',
                    'music': 'music/bgm_ancient.ogg',
                    'choices': [{'id': 'go_coast_choice3',
                                 'text': '“你愿意作证吗？”',
                                 'next_node': 'coast_choice',
                                 'effects': {'hidden_flags_add': 'ahai_fourth'},
                                 'sound': 'sounds/sfx_choice.ogg'}]},
 'coast_choice': {'id': 'coast_choice',
                  'title': '等你拿主意',
                  'text': '阿海看着你，等你拿主意。海风把他的衣角吹得猎猎响，滩涂上的水光一明一暗。\n'
                          '\n'
                          '“你要我怎么办，你说。”他把那根没点着的烟夹回耳朵上，“我这条命，今天是拣回来的。可我家里的，还在渔村等着。”\n'
                          '\n'
                          '他顿了顿，声音低下去：“你要是让我去对质，我怕我腿软。可你要是让我躲，我也躲不了几天。”',
                  'background': 'backgrounds/bloody_coast.png',
                  'character': 'characters/fisherman_normal.png',
                  'character_pos': 'center',
                  'music': 'music/bgm_ancient.ogg',
                  'choices': [{'id': 'record_ahai',
                               'text': '掏出录音机，按下红键：“对着它，再说一遍。”',
                               'next_node': 'coast_record',
                               'effects': {'morality': 1},
                               'sound': 'sounds/sfx_choice.ogg'},
                              {'id': 'send_ahai',
                               'text': '“别作证了。我找条船，今晚送你走。”',
                               'next_node': 'coast_protect',
                               'effects': {'morality': 2, 'hidden_flags_add': 'saved_ahai', 'aff_ahai': 1},
                               'sound': 'sounds/sfx_choice.ogg'},
                              {'id': 'ask_ahai_trust',
                               'text': '（他信你）“还有一件事，你没说吧？”',
                               'next_node': 'ahai_trust',
                               'effects': {'hidden_flags_add': 'q_ahai_trust'},
                               'show_if': {'min_aff_ahai': 2, 'not_flag': 'q_ahai_trust'},
                               'sound': 'sounds/sfx_choice.ogg'}]},
 'ahai_trust': {'id': 'ahai_trust',
                'title': '剂量不对',
                'text': '阿海犹豫了很久，把那根烟从耳朵上取下来，又放回去，才低声开口。\n'
                        '\n'
                        '“三年前那晚，我躲在礁石后面，还听见一句话。那个穿白大褂的，在洞口说了一句——‘剂量不对，他快不行了’。”\n'
                        '\n'
                        '“另一个声音说，来不及了，按原来说的办。”\n'
                        '\n'
                        '他搓着手，指节发白：“我一直不敢讲。这句话讲出来，他们就知道是我听见的。”\n'
                        '\n'
                        '他抬头看你：“你答应我，到了厅上，别让他们看出来这话是我说的。”',
                'background': 'backgrounds/bloody_coast.png',
                'character': 'characters/fisherman_normal.png',
                'character_pos': 'center',
                'music': 'music/bgm_suspense.ogg',
                'choices': [{'id': 'go_coast_choice4',
                             'text': '“我答应你。”回到阿海面前。',
                             'next_node': 'coast_choice',
                             'effects': {'aff_ahai': 1, 'hidden_flags_add': 'ahai_doctor'},
                             'sound': 'sounds/sfx_choice.ogg'}]}}

ENDINGS = {'good_ending': {'id': 'good_ending',
                 'name': '真相大白',
                 'description': '录音带里的证词，让三张脸再也无法拼出同一套说辞。\n'
                                '真凶伏法，正义得到伸张。\n'
                                '雾隐岛的浓雾开始消散，阳光重新照亮岛屿。\n'
                                '秦婉儿继承家族，推动改革，岛屿迎来新生。\n'
                                '\n'
                                '有时候，真相虽然残酷，但唯有面对才能前进。',
                 'background': 'backgrounds/ending_good.png',
                 'music': 'music/bgm_ending_good.ogg'},
 'medium_ending': {'id': 'medium_ending',
                   'name': '悬案未决',
                   'description': '你带走了能带走的东西，剩下的留在了雾里。\n'
                                  '证据不足，案件成为又一桩悬案。\n'
                                  '你带着满腹疑惑离开，背后的岛屿重新隐入浓雾。\n'
                                  '\n'
                                  '但你知道，真相总有一天会水落石出。',
                   'background': 'backgrounds/ending_medium.png',
                   'music': 'music/bgm_ending_medium.ogg'},
 'bad_ending': {'id': 'bad_ending',
                'name': '误入歧途',
                'description': '贪婪蒙蔽了双眼，你带走了受诅咒的宝藏。\n浓雾永远追随着你的船，每晚都能听到亡魂的哀嚎。\n\n有时候，最可怕的诅咒不是来自外界，而是来自内心。',
                'background': 'backgrounds/ending_bad.png',
                'music': 'music/bgm_ending_bad.ogg'},
 'hidden_ending': {'id': 'hidden_ending',
                   'name': '诅咒终结',
                   'description': '你空着手来，解除了百年诅咒，海盗王的灵魂得以安息。\n'
                                  '怀表重新转动，时间之轮开始旋转。\n'
                                  '雾隐岛迎来新的黎明，阳光第一次穿透浓雾。\n'
                                  '\n'
                                  '结束，才是真正的开始。',
                   'background': 'backgrounds/ending_hidden.png',
                   'music': 'music/bgm_ending_hidden.ogg'},
 'forgiveness_ending': {'id': 'forgiveness_ending',
                        'name': '宽恕之路',
                        'description': '你给了三人改过自新的机会。\n'
                                       '祭司公开诅咒真相，医生研究解药，管家帮助重建。\n'
                                       '\n'
                                       '秦婉儿继承家族，推动改革。\n'
                                       '\n'
                                       '有时候，宽恕比惩罚更需要勇气。',
                        'background': 'backgrounds/ending_medium.png',
                        'music': 'music/bgm_ending_medium.ogg'}}

ITEMS = {'protective_talisman': {'name': '护身符咒', 'description': '老祭司给的符咒\n“祖先认了你，雾里的东西就不敢近身”'},
 'bloody_dagger': {'name': '染血祭祀匕首', 'description': '净坛时握过的仪式匕首\n刃上凝着一滴早已干透的黑血'},
 'medical_records': {'name': '三份病历', 'description': '秦砚与秦振海的病历\n瞳孔针尖、幻视、心律紊乱——同一套症状'},
 'waner_letter': {'name': '秦少主的信', 'description': '秦砚写给妹妹的绝笔信\n“诅咒是假的，可人心比诅咒更可怕”'},
 'experiment_notes': {'name': '实验笔记', 'description': '记录雾隐草毒素提取方法的笔记\n最后一页写着：“剂量控制失败，必须销毁所有证据”'},
 'witness_testimony': {'name': '证人证词录音', 'description': '老渔民阿海的证词录音\n三年前那个雨夜，谁提灯、谁递刀、谁望风'},
 'treasure_map': {'name': '宝藏海图', 'description': '标记海盗王宝藏的羊皮海图\n礁缝旁写着四个字：潮落可入'}}

PEOPLE = {'waner': '秦婉儿', 'priest': '老祭司', 'doctor': '林知衡', 'ahai': '阿海'}


def ending_for_node(node_id: str):
    """返回终局节点对应的结局文案，非终局节点返回 None。"""
    node = STORY_DATA.get(node_id)
    if not node or not node.get("ending"):
        return None
    return ENDINGS.get(node["ending"])


def ending_node_for(ending_id: str):
    """返回声明了某结局文案的终局节点编号。"""
    for node_id, node in STORY_DATA.items():
        if node.get("ending") == ending_id:
            return node_id
    return None


def reachable_nodes():
    """从起始剧情节点出发可达的全部节点编号（含路由节点）。"""
    seen = {"start"}
    queue = ["start"]
    while queue:
        node_id = queue.pop()
        node = STORY_DATA.get(node_id, {})
        for choice in node.get("choices", []):
            nxt = choice["next_node"]
            if nxt in STORY_DATA and nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
        for route in node.get("routes", []):
            nxt = route["to"]
            if nxt in STORY_DATA and nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def validate_story_graph():
    """校验剧情图，返回悬空选择/路由去向与不可达节点。"""
    dangling = []
    for node_id, node in STORY_DATA.items():
        for choice in node.get("choices", []):
            if choice["next_node"] not in STORY_DATA:
                dangling.append((node_id, choice.get("id"), choice["next_node"]))
        for route in node.get("routes", []):
            if route["to"] not in STORY_DATA:
                dangling.append((node_id, "route", route["to"]))
    unreachable = sorted(set(STORY_DATA) - reachable_nodes())
    return dangling, unreachable
