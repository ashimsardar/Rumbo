"""Build original A1/A2 expansion lessons, coverage map and downloadable study pack."""
import json,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'dist'
modules=sorted(json.loads((ROOT/'curriculum/modules.json').read_text()),key=lambda m:(m['after'],m['id']))
base='https://cvc.cervantes.es/ensenanza/biblioteca_ele/plan_curricular/'
sources={
 'grammar':['Instituto Cervantes grammar inventory',base+'niveles/02_gramatica_inventario_a1-a2.htm'],
 'functions':['Instituto Cervantes communicative functions',base+'niveles/05_funciones_inventario_a1-a2.htm'],
 'pragmatics':['Instituto Cervantes pragmatic strategies',base+'niveles/06_tacticas_pragmaticas_inventario_a1-a2.htm'],
 'genres':['Instituto Cervantes spoken and written text types',base+'niveles/07_generos_discursivos_inventario_a1-a2.htm'],
 'general':['Instituto Cervantes general notions',base+'niveles/08_nociones_generales_inventario_a1-a2.htm'],
 'notions':['Instituto Cervantes topic and vocabulary domains',base+'niveles/09_nociones_especificas_inventario_a1-a2.htm'],
 'pronunciation':['Instituto Cervantes pronunciation and prosody',base+'niveles/03_pronunciacion_inventario_a1-a2.htm'],
 'spelling':['Instituto Cervantes spelling inventory',base+'niveles/04_ortografia_inventario_a1-a2.htm'],
 'culture':['Instituto Cervantes sociocultural inventory',base+'niveles/11_saberes_y_comportamientos_inventario.htm'],
 'learning':['Instituto Cervantes learning procedures',base+'niveles/13_procedimientos_aprendizaje_inventario.htm'],
 'aula1':['Aula Internacional Plus 1, Difusión, public digital contents','https://www.blinklearning.com/coursePlayer/curso2.php?idcurso=4647358'],
 'aula2':['Aula Internacional Plus 2, Difusión, public digital contents','https://marsupial.blinklearning.com/coursePlayer/curso2.php?idcurso=4703194'],
 'dele':['Instituto Cervantes DELE A2 exam guide, 2022','https://pro.cervantes.es/documents/d/tanger/dele_a2_v2020_guia_de_examen_0-pdf?download=true']}
rows=[]
def row(group,title,days,added,before,source):rows.append(dict(group=group,title=title,days=days,modules=added.split() if added else [],before=before,source=source))
row('Grammar','Nouns, articles, gender and plurals',[5,8,15,16],'M02 M04 M17','Present, with limited contextual practice','grammar')
row('Grammar','Adjectives, agreement and comparison',[8,10,15,25],'M02 M08','Present','grammar')
row('Grammar','Demonstratives and possessives',[2,6,24,25,47],'M02 M17','Present, neutral demonstratives brief','grammar')
row('Grammar','Numbers, quantities and negatives',[4,16,17,23,26],'M10 M15 M17','Present, fractions and measures brief','grammar')
row('Grammar','Subject, object and prepositional pronouns',[5,7,11,22,27,34,44],'M17 M19','Object forms present, prepositional forms brief','grammar')
row('Grammar','Questions and exclamations',[2,3,4,28],'M01 M17 M18','Questions present, exclamations brief','grammar')
row('Grammar','Adverbs and spatial expressions',[9,12,14,19,37,41],'M04 M16 M17','Present, restriction and manner brief','grammar')
row('Grammar','Present regular, irregular and reflexive verbs',[5,7,11,12,17,18],'M03 M04','Present','grammar')
row('Grammar','Ser, estar, hay and tener',[5,6,10,13,15,30,37,42],'M04 M06 M09','Present','grammar')
row('Grammar','Gustar, interests, sensations and ability',[7,12,17,21,42],'M03 M06 M09','Likes introduced too late for the A1 route','grammar')
row('Grammar','Preterite, imperfect and perfect',[35,36,37,38,39,40,41],'M13 M11 M16','Present, more independent transfer needed','grammar')
row('Grammar','Plans, aspect and verbal expressions',[18,30,32,34,35,41,45],'M16 M19','Present, stopping and continuation brief','grammar')
row('Grammar','Commands, obligation and permission',[14,30,43,44],'M07 M10 M19','Present, applied contrast brief','grammar')
row('Grammar','Prepositions and phrase construction',[6,13,14,16,23,28,29,31],'M04 M07 M15 M17','Present','grammar')
row('Grammar','Coordination, relatives, reports and simple conditions',[10,20,25,29,33,37,45,47,49,50],'M11 M12 M16 M20','Present','grammar')
row('Communication','Ask, give, confirm and correct information',[1,3,4,9,13,28,29,48],'M01 M07 M20','Present','functions')
row('Communication','Opinions, knowledge, certainty and preferences',[7,12,21,25,33],'M03 M11 M17','Present, opinions need clearer fact distinction','functions')
row('Communication','Feelings, wishes and reactions',[10,21,30,32,42],'M05 M06 M09','Social reactions and emotional support brief','functions')
row('Communication','Requests, permission, advice and negotiation',[16,18,30,43,44,45],'M07 M09 M19','Present, sustained interaction limited','functions')
row('Communication','Greetings, thanks, apologies and invitations',[1,2,5,31,32,38],'M05 M06 M14','Basic forms present, wider routines brief','functions')
row('Communication','Turn-taking, repair and clarification',[3,14,33,48,50],'M01 M19 M20','Present, extended repair limited','pragmatics')
row('Skills','Reading across practical text types',[3,9,20,25,29,35,40,47],'M13 M07 M08 M10 M11 M15 M20','Very short texts and one question per core day','genres')
row('Skills','Listening for gist, detail and changed information',[13,14,29,31,41,48,50],'M05 M13 M07 M11 M19 M20','Scripts present, narrow situations and voice quality limitation','genres')
row('Skills','Spoken production and interaction',[5,10,20,30,40,45,50],'M05 M06 M14 M19 M20','Present, more varied multi-turn tasks needed','genres')
row('Skills','Written production and interaction',[20,31,36,40,49,50],'M13 M08 M10 M11 M19 M20','Prompts present, wider formats and models needed','genres')
domains=[
 ('Body, appearance and life stages',[6,8,35,40,42],'M06 M09','Present, body actions and health contexts brief'),
 ('Personality, feelings and sensations',[10,21,42],'M06 M09','Brief'),
 ('Identity, documents and personal possessions',[1,4,5,20,28,41],'M01 M02 M17','Present'),
 ('Family, relationships and celebrations',[2,6,24,31,32,38],'M05 M06 M14','Relationships and social conventions brief'),
 ('Food, nutrition, recipes and utensils',[16,17,22,26],'M10','Recipes, labels and kitchen instructions thin'),
 ('Education, qualifications and learning',[3,7,9,35],'M01 M13','Qualifications and applications thin'),
 ('Employment, schedules and job search',[7,36,39,49],'M13','Job search and application production thin'),
 ('Leisure, games, sports and events',[12,21,32,33,46],'M03 M05 M11','Early A1 likes and practical leisure choices thin'),
 ('Information, correspondence, telephone and media',[4,29,34,48,49],'M07 M11 M15','Media schedules, diary and news comparison thin'),
 ('Housing, furniture and domestic routines',[15,25,30,37],'M04 M08','Household duties, rental costs and utilities thin'),
 ('Postal, financial, health and public services',[13,14,23,28,29,42,43],'M07 M08 M09 M15 M19','Postal and administrative tasks thin'),
 ('Shopping, clothing, packaging and payment',[15,22,23,24,26,27],'M07 M08 M10','Packaging and service conditions thin'),
 ('Health, hygiene, symptoms and appointments',[11,42,43],'M09','Appointments, dentistry and prevention contexts thin'),
 ('Travel, accommodation and transport',[13,14,15,18,28,29,31,41,45],'M08 M12 M20','Present'),
 ('Everyday money, trade, businesses and energy',[23,36,39],'M07 M15','Brief'),
 ('Everyday science, maths and technology',[4,23,34],'M15','Measures, materials and basic digital tasks thin'),
 ('Institutions, society and civic information',[28,43],'M15','Government and local notices thin'),
 ('Arts, cultural events, literature and film',[12,32,33,40],'M03 M11 M14','Text types and cultural contexts thin'),
 ('Beliefs, traditions and religious sites',[38],'M14','Brief'),
 ('Geography, nature, weather, animals and plants',[19,37],'M12','Animals, plants and outdoor notices thin')]
for title,days,added,before in domains:row('Topic domains',title,days,added,before,'notions')
row('General notions','Existence, quantity, space, time, quality and evaluation',[4,9,10,14,19,23,25,28,31,37],'M04 M10 M12 M15 M16 M17','Present across lessons, measures and evaluation brief','general')
row('Learning and culture','Pronunciation, prosody and connected speech',[1,2,3,7,8,19,35,39],'M18','Device model and short drills, no automatic pronunciation grading','pronunciation')
row('Learning and culture','Spelling, accents and punctuation',[1,3,4,8,9,19,28,44],'M02 M18','Present, contrasts and editing need more practice','spelling')
row('Learning and culture','Cultural awareness and respectful comparison',[2,5,16,31,38],'M05 M06 M14','Brief','culture')
row('Learning and culture','Learning strategies, self-review and delayed recall',[3,20,46,50],'M01 M05 M20','Spaced recall present, explicit learning reflection thin','learning')
bookmap=[
 ['Aula 1, opening unit and U1','Classroom and personal identity',[1,2,3,4,5],['M01','M02']],
 ['Aula 1, U2','Learning goals and reasons',[3,7,12],['M01','M03']],
 ['Aula 1, U3','Places and geography',[13,14,19],['M12']],
 ['Aula 1, U4','Choosing and describing things',[8,15,24,25],['M02']],
 ['Aula 1, U5','Friends and relationships',[2,6,8,10],['M05','M06']],
 ['Aula 1, U6','Daily routines',[9,11,12],['M04']],
 ['Aula 1, U7','Food and meals',[16,17,22,26],['M10']],
 ['Aula 1, U8','Neighbourhood and home',[14,15,25,30],['M04','M08']],
 ['Aula 1, U9','Abilities and experience',[7,12,38],['M03']],
 ['Aula 2, U1','Learning habits',[7,11,12],['M01','M16']],
 ['Aula 2, U2','Life history',[35,36,39,40],['M13','M16']],
 ['Aula 2, U3','People and relationships',[8,10,24],['M06']],
 ['Aula 2, U4','Housing',[15,25,30],['M04','M08']],
 ['Aula 2, U5','Everyday interaction',[29,31,34,48,49],['M07','M19']],
 ['Aula 2, U6','Leisure and events',[12,32,33],['M03','M11']],
 ['Aula 2, U7','Food choices',[16,17,22,26],['M10']],
 ['Aula 2, U8','Wellbeing',[11,21,42],['M09']],
 ['Aula 2, U9','Changes over time',[37,40],['M11','M16']],
 ['Aula 2, U10','Past experiences and events',[35,36,38,39,40],['M14','M16','M20']]]
# Short supplementary explanations cover small grammar distinctions found in the inventory.
reference=[
 dict(title='Article choices and shortened adjectives',text='Use el agua fría but las aguas frías. Agua remains feminine, and el replaces la immediately before a singular feminine noun beginning with stressed a. Say un buen libro, una buena novela, un gran día and el primer piso. Bueno, malo, grande, primero and tercero have common shortened forms before suitable nouns. General plural likes use los or las, while unmodified professions after ser often omit the article.',examples=['El agua está fría.','Es un buen hotel y una buena habitación.'],module='M02'),
 dict(title='Quantity, indefinite forms and negation',text='Use otro libro, not un otro libro. Todo el día refers to the whole day, todos los días to every day and todo on its own to everything. Cada normally takes a singular noun. Mucho agrees before a noun, muy modifies an adjective and bastante can mean enough or quite according to context. Alguno shortens to algún before a masculine singular noun. Nadie viene and no viene nadie have the same negative meaning.',examples=['Todos los días leo otro capítulo.','Cada estudiante tiene bastantes libros.'],module='M17'),
 dict(title='Impersonal constructions and existence in the past',text='Se habla español does not identify the speaker. Se venden libros agrees with a plural thing being sold. Weather and existence often use impersonal verbs. Hay, había and hubo stay singular in standard existence statements. Había gives background and hubo presents an event as a whole. Infinitives can act as a subject, as in nadar es bueno.',examples=['Había tres personas en recepción.','Hubo dos reuniones y se vendieron veinte entradas.'],module='M16'),
 dict(title='Basic logical links and future expressions',text='Use y for addition, o for an alternative, ni for negative coordination, pero for contrast, porque for a cause and por eso for a result. Que links a noun to information about it, donde links a place, and dice que or pregunta si passes on simple information. Si + present can introduce a realistic condition. Ir a + infinitive expresses a plan. The full future conjugation and open-ended subjunctive study are extensions beyond this core A1/A2 inventory. Polite chunks such as me gustaría can be learned as useful expressions.',examples=['Si llueve, vamos a visitar el museo.','Dice que el café donde comimos está cerrado.'],module='M19')]
data=dict(version='4.0-curriculum-20261224',audited='2026-12-24',modules=modules,sources=sources,coverage=rows,bookmap=bookmap,reference=reference)
(OUT/'curriculum.js').write_text('/* Original Rumbo expansion lessons. Generated by curriculum/build.py. */\nconst curriculum='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
lesson_dir=OUT/'lessons'
for m in modules:
 lines=[f"# {m['id']} · {m['level']} · {m['title']}", '',f"Study after core Day {m['after']} · 60-minute suggested session",'', '## Goals','']+['- '+g for g in m['goals']]
 lines+=['','## Study route','', '| Stage | Minutes |','| --- | ---: |']+[f'| {s} | {n} |' for s,n in zip(['Recall','Learn','Read','Listen','Speak','Practice','Write'],m['minutes'])]+['| Total | 60 |','','Pacing is suggested. Repeat or revisit a session when necessary.','', '## Recall · 5 minutes','',f"Retrieve five phrases from core Day {m['after']}. Say an example for each goal above. Check the core lesson only after trying. Repeat missed items twice.",'','## Learn · 12 minutes','']
 for rule in m['rules']:lines += [rule,'']
 lines+=['| Spanish | English |','| --- | --- |']+[f'| {a} | {b} |' for a,b in m['vocab']]
 lines+=['','Read the examples aloud, cover the Spanish and retrieve each item. Change a person, quantity or place in three examples.','']
 for i,c in enumerate(m['checks']):lines+=[f"{i+1}. {c['prompt']} "+' / '.join(c['choices'])]
 lines+=['','## Read · 8 minutes','',m['read'],'','Read for gist, answer from evidence, then summarise in your own words. Change one condition and explain its effect.','']
 for i,c in enumerate(m['readChecks']):lines+=[f"{i+1}. {c['prompt']} "+' / '.join(c['choices'])]
 lines+=['','## Listen · 10 minutes','','Play the message in the app with the transcript hidden. Listen twice, answer, check the transcript, dictate its first sentence, then shadow and relay the key details. The existing device voice is used.','']
 for i,c in enumerate(m['audioChecks']):lines+=[f"{i+1}. {c['prompt']} "+' / '.join(c['choices'])]
 lines+=['','### Listening transcript','',m['audio'],'','## Speak · 10 minutes','',m['sound'],'',m['speak'],'','Respond to a change without reading a model.','',m['change'],'','Give a second answer and change one detail. Check task completion, clarity, verb forms and vocabulary.','', '## Practice · 7 minutes','','Retry all eight objective questions without the explanations. Correct each error and explain the rule. Retrieve all eight vocabulary items. Reviews are suggested after 1, 3, 7, 14 and 28 days.','', '## Write · 8 minutes','',m['write'],'','Draft without the model, check every requested point, then revise a tense, agreement or accent.','', '### One possible model','',m['model'],'','Other natural answers can work. Evaluate task fulfilment, register, coherence, verb forms, agreement and spelling.','', '## Answer key','']
 for name,qs in [('Language',m['checks']),('Reading',m['readChecks']),('Listening',m['audioChecks'])]:
  for i,c in enumerate(qs):lines += [f"- {name} {i+1} — {c['choices'][c['key']]} — {c['why']}"]
 lines+=['','## Review and sources','','Record one corrected example. Retrieve it tomorrow, in 3 days and in a week. Speaking and writing require review and are not automatically certified.','']+['- ['+sources[r][0]+']('+sources[r][1]+')' for r in m['refs']]
 (lesson_dir/(m['id']+'.md')).write_text('\n'.join(lines)+'\n')
report=['# Rumbo A1–A2 curriculum audit','','Reviewed on 24 December 2026. This audit compares the app’s actual core lesson data and exercises with the Instituto Cervantes inventories and the public contents of Aula Internacional Plus 1 and 2.','','## Finding and change','','The original 50-session route had broad grammar coverage and a strong travel focus. Several general-life domains and text types received brief treatment. A1 likes appeared only in the later A2 sequence. Twenty original expansion lessons now provide structured tasks at the relevant points in the route. The expanded plan has 70 suggested one-hour sessions, 160 additional objective questions and separate speaking and writing work. Existing core lesson numbers and progress remain compatible.','','## Scope and limits','','There is no single universal textbook syllabus for A1/A2. The Cervantes inventories are the reference used here. The map below groups their major areas. It is a practical coverage audit, not an item-by-item reproduction of all inventory examples, an official accreditation or a guarantee of mastery. Public coursebook contents were checked. The full licensed workbooks were not inspected. No commercial exercises or recordings were copied. The earlier broad Aula and Uso companion labels were thematic suggestions, not evidence of a page-by-page book audit. The map below replaces those as the verified outline comparison.','','A topic in a lesson demonstrates exposure. The new questions, production tasks and delayed reviews help demonstrate use, but a human reviewer is still needed for speaking and writing. Device-generated listening does not replace exposure to varied natural speakers. The exam room contains unofficial practice. Official unfamiliar samples and independent feedback remain necessary to judge readiness. Seventy hours is a planned amount of guided work and does not establish that every beginner will reach A2 in seventy hours.','','The full future conjugation and general subjunctive system are extension material in the existing route. They are not treated as missing core A1/A2 requirements. Useful fixed polite forms are retained.','','## Recommended sequence','','Keep core Days 1–50 in their current order. Insert each expansion module immediately after its indicated core day. Multiple modules following the same day are ordered by module number. Each adds its own 60-minute session.','', '| Module | Level | After core day | Focus |','| --- | --- | ---: | --- |']
report += [f"| {m['id']} | {m['level']} | {m['after']} | {m['title']} |" for m in modules]
report+=['','## Coverage map','','Present means the original course contains explicit instruction or an applied task. Brief or thin means the treatment or variety needed strengthening. New modules add practice and context. These are editorial judgements from reviewing the course, not numerical CEFR coverage percentages.','', '| Area | Objective group | Original route | Core days | Added lessons |','| --- | --- | --- | --- | --- |']
report += [f"| {r['group']} | {r['title']} | {r['before']} | {', '.join(map(str,r['days']))} | {', '.join(r['modules'])} |" for r in rows]
report+=['','## Coursebook outline comparison','','Unit references use the inspected public digital contents. The English topic labels below are Rumbo’s summaries. They do not reproduce the books’ exercises or claim detailed unit equivalence.','', '| Book section | Shared theme | Related core days | Added lessons |','| --- | --- | --- | --- |']
report += [f"| {b} | {t} | {', '.join(map(str,ds))} | {', '.join(ms)} |" for b,t,ds,ms in bookmap]
report+=['','## Assessment and review','','Every module has three language questions, three reading questions and two listening questions, with answer explanations. Practise the listening before opening its transcript. A first sentence dictation checks transcription. A speaking task includes a changed condition. A writing task includes a model and a content checklist. Objective scores stay separate from self-reported study completion. The app suggests delayed recall at +1, +3, +7, +14 and +28 days. Reviews can add study time beyond the scheduled sessions.','','For A1 use M05 and the A1 exam room as checkpoints. For A2 use M20 and the A2 exam room. The official A2 guide specifies reading, listening, writing and oral interaction tasks. Keep those separate timed sections and seek independent feedback for productive skills.','','## Sources inspected','']+['- ['+v[0]+']('+v[1]+')' for v in sources.values()]
(OUT/'curriculum-audit.md').write_text('\n'.join(report)+'\n')
with zipfile.ZipFile(OUT/'Rumbo-A1-A2-Complete.zip','w',zipfile.ZIP_DEFLATED) as z:
 z.write(OUT/'curriculum-audit.md','START-HERE-Curriculum-Audit.md')
 for p in sorted(lesson_dir.glob('*.md')):z.write(p,'lessons/'+p.name)
print(f'Built {len(modules)} modules, {len(rows)} coverage groups, 70 lesson downloads and complete ZIP')
