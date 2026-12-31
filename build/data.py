# -*- coding: utf-8 -*-
# Contingut psicoeducatiu. Redactat de forma orientativa: cal revisió per un professional col·legiat abans de publicar.

CONDITIONS = [
 dict(slug="ansietat-generalitzada", name="Trastorn d'ansietat generalitzada", group="Ansietat i relacionats", icon="🌊",
  summary="Preocupació excessiva i difícil de controlar, la major part dels dies, durant mesos.",
  what="Totes les persones sentim ansietat de tant en tant. Quan la preocupació és constant, desproporcionada i interfereix en la feina, les relacions o el descans, pot tractar-se d'un trastorn d'ansietat generalitzada (TAG).",
  symptoms=["Preocupació constant per molts temes (salut, feina, família, diners)","Inquietud, sensació d'estar «al límit»","Cansament i dificultat per concentrar-se","Tensió muscular, mal de cap o problemes digestius","Dificultat per agafar el son o son poc reparador","Irritabilitat"],
  myths=[("Només cal «deixar de pensar-hi».","L'ansietat no és una qüestió de voluntat. Hi ha tractaments eficaços i habilitats que s'aprenen."),("L'ansietat sempre és dolenta.","És una resposta natural que ens protegeix. Es converteix en problema quan és intensa, constant i desproporcionada.")],
  when="Si la preocupació t'ocupa gran part del dia, et costa funcionar amb normalitat o fa més de sis mesos que dura, consulta amb el teu metge de família o un psicòleg.",
  treatment="Les guies clíniques recomanen com a primera opció la teràpia cognitivo-conductual (TCC), que ensenya a gestionar les preocupacions. En alguns casos el professional pot valorar també tractament farmacològic. La decisió sempre és d'un professional sanitari.",
  family=["Escolta sense minimitzar («no és per tant»).","Evita donar-li la raó en cada por, però també forçar-lo a enfrontar-s'hi de cop.","Anima'l a demanar ajuda i ofereix-te a acompanyar-lo a la primera visita."]),
 dict(slug="trastorn-de-panic", name="Trastorn de pànic i agorafòbia", group="Ansietat i relacionats", icon="💨",
  summary="Atacs de pànic inesperats i por que tornin a passar.",
  what="Un atac de pànic és una onada intensa de por que arriba al seu punt màxim en pocs minuts. Quan es repeteixen i genera por constant a patir-ne un altre, parlem de trastorn de pànic. Pot anar acompanyat d'evitar llocs o situacions (agorafòbia).",
  symptoms=["Palpitacions, ofec, pressió al pit","Marejos, formigueig, sudoració o tremolors","Sensació d'irrealitat o de perdre el control","Por de «tornar-se boig» o de morir (tot i que l'atac no és perillós en si mateix)","Evitar llocs on s'han tingut atacs"],
  myths=[("Un atac de pànic pot provocar un infart.","L'atac és molt desagradable però no és perillós. Si és la primera vegada o tens dubtes, consulta sempre un metge per descartar causes físiques.")],
  when="Si has tingut un atac de pànic per primera vegada, consulta per descartar causes físiques. Si es repeteixen o comencen a limitar la teva vida, busca ajuda professional.",
  treatment="La TCC amb exposició gradual i tècniques de respiració i interpretació de les sensacions és el tractament amb més evidència. El professional pot valorar també medicació.",
  family=["Durant l'atac, mantén la calma, parla amb veu suau i recorda-li que passarà.","No l'ajudis a evitar-ho tot: l'evitació manté el problema.","Respecta el seu ritme en l'exposició gradual."]),
 dict(slug="ansietat-social", name="Trastorn d'ansietat social", group="Ansietat i relacionats", icon="🫥",
  summary="Por intensa a ser jutjat o avergonyit en situacions socials.",
  what="Va més enllà de la timidesa. Hi ha una por persistent a ser avaluat negativament, que porta a evitar situacions com parlar en públic, conèixer gent o menjar davant dels altres.",
  symptoms=["Por intensa abans i durant situacions socials","Roseguera, sudoració, tremolor, veu tremolosa","Anticipar l'escena durant dies","Evitar situacions o suportar-les amb gran malestar","Autocrítica després d'una interacció"],
  myths=[("És només timidesa.","La timidesa és un tret de caràcter. L'ansietat social causa un malestar significatiu i limita la vida.")],
  when="Quan la por t'impedeix estudiar, treballar, fer amistats o participar en activitats que t'agradarien.",
  treatment="La TCC centrada en pensaments i exposició gradual a les situacions temudes. També es pot valorar medicació.",
  family=["No l'obliguis a exposar-se de cop.","Celebra els petits avenços.","Evita burlar-te o etiquetar-lo de «vergonyós»."]),
 dict(slug="toc", name="Trastorn obsessivocompulsiu (TOC)", group="Ansietat i relacionats", icon="🔁",
  summary="Pensaments intrusius (obsessions) i rituals (compulsions) que alleugen l'angoixa breument.",
  what="Les obsessions són pensaments, imatges o impulsos no desitjats que provoquen angoixa. Les compulsions són conductes o actes mentals repetits per reduir-la. Ocupa molt de temps i interfereix en la vida diària.",
  symptoms=["Pors de contaminació, d'errors, de fer mal o de tenir «pensaments terribles»","Rentar-se, comprovar, ordenar o repetir de forma excessiva","Necessitat de simetria o exactitud","Rituals mentals (comptar, resar, repetir frases)","Demanar tranquil·litat constantment"],
  myths=[("El TOC és ser molt ordenat.","Ser ordenat és un tret. El TOC provoca sofriment i no és un gust."),("Tenir pensaments intrusius vol dir que ets perillós.","Són molt comuns. En el TOC tenen un pes desproporcionat, però no signifiquen res sobre qui ets.")],
  when="Quan els rituals ocupen més d'una hora al dia, generen malestar o limiten la vida.",
  treatment="La TCC amb exposició i prevenció de resposta és el tractament de primera línia. Els fàrmacs inhibidors de la recaptació de serotonina poden ser útils en alguns casos, sempre amb prescripció.",
  family=["No participis en els rituals ni donis tranquil·litat repetida: sense voler, els reforça.","Mostra empatia sense judici.","Facilita l'accés a un especialista en TOC."]),
 dict(slug="estres-posttraumatic", title="Estrès posttraumàtic (TEPT) – símptomes i ajuda", name="Trastorn d'estrès posttraumàtic (TEPT)", group="Trauma i dol", icon="⚡",
  summary="Reaccions persistents després d'una experiència traumàtica.",
  what="Pot aparèixer després d'haver viscut o presenciat un esdeveniment amenaçador (accident, agressió, violència, guerra, pèrdua sobtada). El cos i la ment es queden en «alerta» mesos o anys després.",
  symptoms=["Records o malsons recurrents","Evitar persones, llocs o converses relacionades","Hipervigilància, ensurts, irritabilitat","Emocions apagades o sensació de desconnexió","Culpa o pensaments negatius sobre un mateix o el món"],
  myths=[("Només els soldats pateixen TEPT.","Qualsevol persona exposada a un trauma pot desenvolupar-lo."),("Cal «superar-ho» sol.","Les persones es poden recuperar amb el suport i tractament adequats.")],
  when="Si més d'un mes després d'un fet traumàtic els símptomes continuen o empitjoren, o si afecten la teva vida.",
  treatment="Teràpies centrades en el trauma (TCC centrada en el trauma, EMDR) són les que tenen més evidència. Han de ser dutes per professionals formats.",
  family=["No pressionis perquè expliqui el que va passar.","Ofereix un entorn previsible i segur.","Cuida't tu també: acompanyar un trauma desgasta."]),
 dict(slug="depressio", name="Depressió", group="Estat d'ànim", icon="🌧️",
  summary="Tristesa persistent o pèrdua d'interès que afecta la vida diària.",
  what="La depressió és més que estar trist uns dies. És un trastorn de l'estat d'ànim que afecta la forma de sentir, pensar i actuar, i que dura setmanes o mesos.",
  symptoms=["Tristesa o buit la major part del dia","Pèrdua d'interès o plaer en les activitats","Canvis en la gana, el pes o el son","Cansament i manca d'energia","Sentiments de culpa o d'inutilitat","Dificultat per concentrar-se o decidir","Pensaments de mort o de no voler viure (veure l'apartat d'ajuda urgent)"],
  myths=[("És debilitat o falta de voluntat.","És un problema de salut amb causes biològiques, psicològiques i socials."),("Si tens una vida «bona», no pots estar deprimit.","La depressió pot aparèixer sense un motiu aparent.")],
  when="Si els símptomes duren més de dues setmanes i afecten la teva vida. Si tens pensaments de fer-te mal, demana ajuda immediatament (112 / 024).",
  treatment="Segons la gravetat: psicoteràpia (TCC, activació conductual, teràpia interpersonal), antidepressius o una combinació. L'exercici, la rutina del son i el suport social ajuden com a complement.",
  family=["Escolta sense intentar «animar» a la força.","Proposa petites activitats compartides, sense exigir.","Pren seriosament qualsevol comentari sobre no voler viure i pregunta-li directament amb calma."]),
 dict(slug="trastorn-bipolar", name="Trastorn bipolar", group="Estat d'ànim", icon="🎢",
  summary="Alternança d'episodis d'ànim elevat (mania/hipomania) i de depressió.",
  what="Es caracteritza per canvis marcats de l'estat d'ànim i de l'energia. Els episodis d'eufòria o irritabilitat intensa s'alternen amb episodis depressius, amb períodes d'estabilitat entremig.",
  symptoms=["Períodes amb molta energia, poc son i molta activitat","Idees grandioses, parla accelerada, impulsivitat","Despeses o conductes de risc","Períodes depressius amb tristesa i falta d'energia"],
  myths=[("Són canvis d'humor normals.","Els episodis bipolars són més intensos i duradors i afecten el funcionament."),("Amb medicació ja no cal teràpia.","La psicoeducació i la rutina són pilars del tractament.")],
  when="Consulta amb un psiquiatre si has notat períodes amb energia i activitat inusualment alts o canvis d'humor marcats.",
  treatment="El tractament habitual combina estabilitzadors de l'ànim prescrits per psiquiatria amb psicoeducació i regularitat de rutines (son, horaris). No s'ha d'abandonar la medicació sense consultar el professional.",
  family=["Aprèn a reconèixer els senyals d'alerta d'un nou episodi.","Evita discutir idees durant un episodi maníac.","Ajuda a mantenir horaris regulars de son."]),
 dict(slug="burnout", name="Burnout (esgotament professional)", group="Estrès i feina", icon="🔥",
  summary="Esgotament causat per un estrès laboral cronificat que no s'ha pogut gestionar.",
  what="El burnout, o síndrome de desgast ocupacional, és el que pot aparèixer quan l'estrès a la feina es manté durant molt de temps i no es resol. L'Organització Mundial de la Salut (OMS) el descriu a la CIE-11 com un fenomen laboral, no com una malaltia ni un trastorn mental, i només el relaciona amb el context de la feina. No és el mateix que una setmana dura: l'esgotament es manté i canvia la manera de viure la feina. Els símptomes s'assemblen als de la depressió o l'ansietat i poden coincidir-hi, per això convé que ho valori un professional.",
  symptoms=["Esgotament i sensació de no tenir energia, també després de descansar","Distància mental respecte de la feina: cinisme, negativitat o desmotivació","Sensació de ser menys eficaç, de no arribar a res o de fer-ho tot malament","Dificultat per concentrar-se, per recordar o per decidir","Irritabilitat o emocions que es desborden amb facilitat","Problemes de son, mal de cap, tensió muscular o molèsties digestives","Un cansament que no millora ni el cap de setmana ni de vacances"],
  myths=[("El burnout és cosa de persones dèbils o que no saben gestionar el temps.","L'OMS el relaciona amb un estrès laboral crònic que no s'ha pogut gestionar, i l'Institut Nacional de Seguretat i Salut en el Treball (INSST) explica que sorgeix sobretot de condicions d'organització del treball perjudicials. No és una qüestió de caràcter."),("Amb unes vacances ja es soluciona.","El descans ajuda, però si les causes continuen (càrrega excessiva, manca de control, poc reconeixement, conflictes) l'esgotament torna. Sovint cal canviar també alguna cosa a la feina."),("És un diagnòstic mèdic.","A la CIE-11 és un «fenomen ocupacional», no una malaltia. Un professional pot valorar si hi ha, a més, depressió, ansietat o un altre problema que es pugui tractar.")],
  when="Si l'esgotament dura setmanes, afecta la feina i la vida personal, dorms malament o et sents sense esperança, parla-ho amb el teu metge de família o amb un psicòleg. També pots consultar el servei de prevenció de riscos laborals de l'empresa. Si tens pensaments de fer-te mal o de no voler viure, truca ara al 024 o al 112.",
  treatment_title="Què sol ajudar",
  treatment="Com que no és un diagnòstic mèdic, no hi ha un únic tractament: depèn de cada persona i de cada feina. Habitualment es combinen el descans, canvis a la feina (càrrega, límits, horaris, suport), ajuda psicològica per gestionar l'estrès i posar límits, i recuperar activitats que et fan bé. Si hi ha depressió o ansietat associades, es tracten amb els recursos habituals. Parlar amb el metge sobre adaptacions de la feina o una baixa laboral és una decisió d'un professional sanitari.",
  family=["Escolta sense dir «només cal descansar» ni «no és per tant».","Pregunta com pots ajudar: assumir tasques de casa durant un temps pot ser una gran ajuda.","Anima'l a consultar un metge o un psicòleg, sobretot si dorm molt malament, s'aïlla o parla de no veure sortida.","Respecta que potser necessiti canviar d'horari o de feina, i que no és una decisió fàcil."]),
 dict(slug="trastorns-alimentaris", title="Trastorns alimentaris (TCA) – símptomes i ajuda", name="Trastorns de la conducta alimentària", group="Alimentació", icon="🍽️",
  summary="Anorèxia, bulímia i trastorn per afartament: una relació afectada amb el menjar i el cos.",
  what="Són problemes de salut mental greus, no capritxos ni una qüestió de voluntat. Inclouen restricció alimentària, afartaments i conductes compensatòries, i una preocupació excessiva pel pes i la imatge corporal.",
  symptoms=["Restricció alimentària o por intensa a engreixar-se","Afartaments seguits de culpa i conductes compensatòries","Preocupació constant pel pes i el cos","Evitar menjar en públic, ritualitzar els àpats","Aïllament, canvis d'humor, cansament"],
  myths=[("Només afecten noies adolescents.","Poden afectar persones de qualsevol edat i gènere."),("Es nota a simple vista: qui té un TCA està molt prim/a.","La gran majoria de persones amb un TCA tenen un pes dins del que es considera «normal». Tots els TCA són greus, i la recuperació completa és possible."),("És una moda o una qüestió de vanitat.","Són trastorns greus amb risc per a la salut física i mental.")],
  when="Com més aviat es demana ajuda, millor el pronòstic. Consulta si hi ha pèrdua de pes important, mareigs, pèrdua de la menstruació o conductes compensatòries.",
  treatment="Requereix un abordatge multidisciplinari: metge, psicòleg, psiquiatre i nutricionista. En adolescents, la família és part clau del tractament.",
  family=["No comentis el pes ni el cos, ni per bé ni per mal.","No forcis a menjar; busca ajuda professional.","Mantén els àpats en família com un espai tranquil."]),
 dict(slug="esquizofrenia", title="Esquizofrènia i psicosi – símptomes i ajuda", name="Esquizofrènia i trastorns psicòtics", group="Psicosis", icon="🌀",
  summary="Alteracions en la percepció de la realitat: al·lucinacions, deliris i pensament desorganitzat.",
  what="La psicosi implica una pèrdua de contacte amb la realitat. L'esquizofrènia és un dels trastorns psicòtics més coneguts. Amb un tractament adequat, moltes persones tenen una vida plena.",
  symptoms=["Escoltar veus o veure coses que altres no perceben","Idees fixes que no responen a la lògica (deliris)","Pensament i llenguatge desorganitzats","Aïllament social, apatia, falta de motivació","Descuidar la higiene o les activitats habituals"],
  myths=[("L'esquizofrènia és «personalitat múltiple».","No ho és: són condicions totalment diferents."),("Les persones amb esquizofrènia són violentes.","La gran majoria no ho són; són més sovint víctimes que agressores.")],
  when="Davant un primer episodi psicòtic o un canvi brusc de conducta, cal una valoració psiquiàtrica urgent. La intervenció precoç millora el pronòstic.",
  treatment="Tractament antipsicòtic prescrit per psiquiatria, combinat amb psicoeducació, teràpia i suport social i laboral.",
  family=["No discuteixis el contingut dels deliris; mostra't present i tranquil.","Facilita la continuïtat del tractament.","Busca grups de suport per a famílies."]),
 dict(slug="trastorn-limit-personalitat", name="Trastorn límit de la personalitat", group="Personalitat", icon="🎭",
  summary="Inestabilitat emocional intensa, a les relacions i a la imatge d'un mateix.",
  what="Es caracteritza per emocions molt intenses que canvien ràpidament, por a l'abandonament, relacions inestables i impulsivitat. És un trastorn tractable i amb bon pronòstic amb el suport adequat.",
  symptoms=["Por intensa a ser abandonat","Relacions intenses i inestables","Canvis ràpids d'humor","Sensació crònica de buit","Impulsivitat o conductes autolesives","Ira difícil de controlar"],
  myths=[("Són persones manipuladores.","Sovint senten un dolor emocional molt gran i usen les estratègies que tenen."),("No es poden tractar.","Teràpies específiques com la DBT tenen bons resultats.")],
  when="Si les emocions o relacions inestables et fan sofrir de manera continuada, o hi ha autolesions.",
  treatment="Psicoteràpies específiques: teràpia dialèctica conductual (DBT), teràpia basada en la mentalització, entre d'altres.",
  family=["Valida les emocions sense validar totes les conductes.","Posa límits clars i amables.","Busca suport per a tu: acompanyar és exigent."]),
 dict(slug="tdah", title="TDAH en infants i adults – símptomes i ajuda", name="TDAH (Trastorn per dèficit d'atenció i hiperactivitat)", group="Neurodesenvolupament", icon="⚡",
  summary="Dificultats persistents d'atenció, hiperactivitat i/o impulsivitat.",
  what="És un trastorn del neurodesenvolupament que apareix a la infància i pot continuar a l'edat adulta. No és manca d'educació ni de voluntat.",
  symptoms=["Dificultat per mantenir l'atenció","Distracció freqüent, oblits","Inquietud motora, dificultat per estar quiet","Impulsivitat","Desorganització i dificultats per gestionar el temps"],
  myths=[("És un invent actual o una excusa.","Està descrit i investigat des de fa dècades."),("Només afecta els nens.","Molts adults el tenen sense diagnosticar, especialment dones.")],
  when="Si els símptomes afecten l'escola, la feina o les relacions de forma continuada.",
  treatment="Intervenció multimodal: psicoeducació, ajustos a l'escola o la feina, teràpia conductual i, si s'escau, medicació prescrita per un especialista.",
  family=["Estructura rutines i divideix tasques en passos.","Reforça els esforços, no només els resultats.","Evita les etiquetes negatives («gandul», «despistat»)."]),
 dict(slug="trastorn-espectre-autista", title="Autisme (TEA): característiques i suport", name="Trastorn de l'espectre autista (TEA)", group="Neurodesenvolupament", icon="🧩",
  summary="Una manera diferent de comunicar-se, relacionar-se i percebre el món.",
  what="L'autisme és una condició del neurodesenvolupament que dura tota la vida. Cada persona és diferent: les necessitats de suport poden ser molt variades. No és una malaltia que s'hagi de «curar».",
  symptoms=["Diferències en la comunicació i la interacció social","Interessos intensos i específics","Necessitat de rutines i dificultat amb els canvis","Sensibilitat sensorial (sorolls, textures, llums)"],
  myths=[("L'autisme es pot curar amb dietes o vacunes.","No hi ha evidència: les vacunes no causen autisme."),("Les persones autistes no tenen emocions.","Les senten, sovint amb molta intensitat, però les poden expressar diferent.")],
  when="Si sospites que tu o algú proper podria ser autista, consulta amb un servei especialitzat per a una valoració.",
  treatment="No es tracta l'autisme com a tal, sinó que s'ofereixen suports: intervenció precoç, logopèdia, adaptacions educatives i laborals i tractament de condicions associades (ansietat, depressió).",
  family=["Respecta les seves necessitats sensorials i de rutina.","Anticipa els canvis amb temps.","Centra't en les fortaleses i els interessos."]),
 dict(slug="addiccions", name="Addiccions i consum problemàtic", group="Addiccions", icon="🔗",
  summary="Pèrdua de control sobre el consum de substàncies o conductes (joc, pantalles...).",
  what="L'addicció és una malaltia crònica i tractable. Es caracteritza per la dificultat per controlar el consum malgrat les conseqüències negatives.",
  symptoms=["Consumir més del previst o durant més temps","Intents fallits de reduir o deixar-ho","Tolerància i abstinència","Descuidar obligacions i relacions","Continuar malgrat els problemes que causa"],
  myths=[("Només cal voluntat per deixar-ho.","L'addicció afecta els circuits cerebrals; sol requerir suport professional."),("Cal «tocar fons» abans de demanar ajuda.","Com abans es demana ajuda, millor.")],
  when="Si sents que has perdut el control del consum o et preocupa el d'una persona propera.",
  treatment="Abordatge individualitzat: atenció ambulatòria (CAS), teràpia motivacional i cognitivo-conductual, grups d'ajuda mútua i, en alguns casos, medicació o ingrés.",
  family=["Parla des de la preocupació, sense retrets.","Posa límits clars i mantén-los.","Cerca suport per a tu en grups de familiars."]),
 dict(slug="insomni", name="Insomni i problemes de son", group="Son", icon="🌙",
  summary="Dificultat per dormir que afecta el dia a dia.",
  what="El son i la salut mental estan molt lligats: dormir malament pot empitjorar l'ànim i l'ansietat, i viceversa.",
  symptoms=["Dificultat per adormir-se o despertars freqüents","Despertar massa d'hora","Cansament durant el dia","Irritabilitat i dificultat de concentració"],
  myths=[("Cal dormir sempre 8 hores.","Les necessitats varien entre persones."),("Les pastilles són la solució.","Per a l'insomni crònic, la teràpia és el tractament de primera línia.")],
  when="Si canviar els hàbits de son no t'ha ajudat, si fa mesos que dorms malament o si l'insomni afecta tant el teu dia que et costa funcionar.",
  treatment="La teràpia cognitivo-conductual per a l'insomni (TCC-I) és el tractament de primera elecció segons les guies clíniques europea i nord-americana. Les mesures d'higiene del son ajuden: horaris regulars, evitar pantalles, cafeïna i alcohol abans d'anar a dormir, i una habitació fosca, silenciosa i a una temperatura còmoda. Els somnífers només es valoren per a períodes curts i amb control mèdic.",
  family=["Respecta els seus horaris i el descans.","Evita convertir el son en un tema de pressió."]),
 dict(slug="dol", name="Dol i pèrdues", group="Trauma i dol", icon="🕯️",
  summary="Un procés natural de reacció a una pèrdua, que pot necessitar acompanyament.",
  what="El dol és la reacció normal a la pèrdua d'una persona estimada o d'una situació important. No té un calendari ni fases rígides. Cada persona el viu a la seva manera.",
  symptoms=["Tristesa, enyorança, plor","Ràbia, culpa, ansietat","Dificultat per concentrar-se, canvis de son i gana","Sensació d'irrealitat o d'aïllament"],
  myths=[("Cal superar-ho en un temps determinat.","No hi ha termini: cada dol és únic."),("Plorar és de dèbils.","L'expressió emocional és part de la cura.")],
  when="Si després de molts mesos el dolor és tan intens que no pots fer vida normal, o tens pensaments de voler morir per reunir-te amb la persona perduda.",
  treatment="Acompanyament en grups de dol, psicoteràpia centrada en el dol complicat quan cal, i suport social.",
  family=["Acompanya amb la presència, no amb frases fetes.","Parla de la persona perduda si ho desitja.","Ofereix ajuda pràctica (menjar, gestions)."]),
 dict(slug="autolesions-suicidi", title="Pensaments suïcides i autolesions: com demanar ajuda", name="Autolesions i pensaments suïcides", group="Risc i crisi", icon="🤝",
  summary="Si ara estàs pensant a fer-te mal, no estàs sol/a: demana ajuda ara.",
  what="Els pensaments suïcides i les autolesions són formes de dolor emocional molt intens. Són més freqüents del que es creu i es poden tractar, i el suïcidi es pot prevenir. Pots sentir-te millor, encara que ara no ho sembli.",
  symptoms=["Sensació de no tenir sortida o de ser una càrrega","Pensaments de mort o de voler desaparèixer","Despedir-se, regalar pertinences, canvis bruscs de conducta","Autolesions, que són un senyal de patiment emocional greu"],
  myths=[("Parlar-ne dóna idees.","Preguntar directament i amb calma ajuda i no augmenta el risc."),("Qui ho diu, no ho fa.","Tot comentari s'ha de prendre seriosament."),("Qui s'autolesiona només vol cridar l'atenció.","Les autolesions són un senyal de patiment emocional greu i sempre s'han de prendre seriosament.")],
  when="Si ara mateix penses en fer-te mal o en acabar amb la teva vida, truca ara al 112 (emergències) o al 024 (línia de prevenció de la conducta suïcida, gratuïta i 24 h). Si pots, no et quedis sol/a.",
  treatment="Valoració professional urgent o preferent, pla de seguretat, psicoteràpia (TCC, DBT) i, si cal, tractament farmacològic. La recuperació és possible.",
  family=["Pregunta directament i amb calma: «Estàs pensant a fer-te mal?».","Escolta sense jutjar i no et comprometis a guardar el secret.","No el deixis sol/a si hi ha risc immediat i truca al 112."]),
 dict(slug="fobies", name="Fòbies específiques", group="Ansietat i relacionats", icon="🕷️",
  summary="Por intensa i desproporcionada a una cosa o situació concreta (animals, altures, sang, volar...).",
  what="Una fòbia específica és una por molt intensa a un objecte o situació concrets, que gairebé sempre apareix en trobar-lo i que és clarament desproporcionada respecte al perill real. La persona l'evita o el suporta amb molta angoixa. Són de les pors més freqüents i de les que millor responen al tractament.",
  symptoms=["Por o angoixa immediata davant l'estímul (o només de pensar-hi)","Palpitacions, suor, tremolors, sensació d'ofec o de mareig","Evitar situacions (volar, conduir, anar al dentista, veure sang...)","Planificar la vida per no trobar-se amb allò que es tem","Reconèixer que la por és exagerada i, tot i això, no poder controlar-la"],
  myths=[("És una exageració o falta de força de voluntat.","La por és una resposta automàtica del cos. No es soluciona «posant-hi ganes», però sí amb exposició gradual."),("Si m'hi enfronto de cop, se'm passarà.","Una exposició sobtada i sense preparació pot reforçar la por. Funciona millor de manera gradual i pactada.")],
  when="Quan l'evitació limita la feina, els estudis, la salut (p. ex. no anar al metge) o les relacions, o quan la por et genera un malestar important.",
  treatment="Els tractaments habituals són les teràpies psicològiques, sobretot la teràpia cognitivo-conductual (TCC). En alguns casos es poden valorar també la hipnoteràpia o la medicació (antidepressius, betabloquejants o sedants), sempre amb el criteri d'un professional.",
  family=["No et burlis ni la comparis amb la teva por: per a ella és real.","No l'obliguis a exposar-se de cop, però tampoc l'ajudis a evitar-ho tot.","Celebra els petits avenços i respecta el ritme de l'exposició."]),
 dict(slug="tept-complex", name="TEPT complex i trauma continuat", group="Trauma i dol", icon="🧩",
  summary="Efectes del trauma repetit o prolongat, sovint des de la infància: més enllà dels records, afecta com et veus i et relaciones.",
  what="El trauma complex es refereix a experiències repetides o prolongades de les quals és difícil escapar (maltractament, negligència, violència, abús). A més dels símptomes del TEPT, la CIE-11 descriu el TEPT complex amb dificultats per regular les emocions, una imatge negativa d'un mateix i problemes per mantenir relacions properes.",
  symptoms=["Records intrusius, malsons o flashbacks","Evitació de persones, llocs o converses que recorden el que va passar","Emocions molt intenses, difícils de calmar, o sensació d'apagament","Sentiments persistents de vergonya, culpa o de «ser defectuós/a»","Dificultat per confiar en els altres i per mantenir vincles","Sensació de desconnexió del cos o de la realitat (dissociació)"],
  myths=[("Si va passar fa anys, ja hauria d'estar superat.","El trauma no entén de calendari. Els símptomes poden aparèixer o empitjorar molts anys després."),("Si hagués estat tan greu, ho recordaria tot amb claredat.","És habitual que els records del trauma siguin fragmentats o confusos. No invalida l'experiència.")],
  when="Si el passat condiciona el teu present (relacions, son, emocions, consum de substàncies) o si la teva seguretat actual està en risc. Busca un professional amb formació en trauma.",
  treatment="Segons una enquesta d'experts de l'ISTSS, la majoria recomana un abordatge per fases: primer seguretat i estabilització (regulació emocional, habilitats de calma), després el processament del trauma amb teràpies centrades en el trauma (TCC centrada en el trauma, EMDR) i, finalment, reintegració a la vida diària. No tots els professionals hi estan d'acord, i el ritme el marca la persona.",
  family=["Creu-la i no pressionis perquè expliqui detalls: tria ella quan i què compartir.","Fes-li sentir seguretat amb coherència i previsibilitat.","Informa't sobre el trauma: les reaccions intenses no són «dramatitzar»."]),
 dict(slug="ansietat-per-la-salut", title="Ansietat per la salut (hipocondria): símptomes i ajuda", name="Ansietat per la salut (hipocondria)", group="Ansietat i relacionats", icon="🩺",
  summary="Preocupació persistent per tenir o poder patir una malaltia greu, malgrat les revisions mèdiques.",
  what="Hi ha ansietat per la salut quan les sensacions corporals normals s'interpreten com a senyals d'una malaltia greu i la preocupació continua tot i que les proves siguin normals. No és «fer-se el malalt»: el malestar és real. Sovint porta a comprovar-se constantment, a buscar a internet o a demanar moltes visites, o bé a evitar-ho tot.",
  symptoms=["Por constant a tenir o desenvolupar una malaltia greu","Atenció excessiva a sensacions corporals (batecs, dolors, taques)","Comprovar-se el cos, mesurar-se constants o buscar símptomes a internet","Demanar tranquil·litat repetida a familiars o metges","Evitar notícies, hospitals o converses sobre malalties","Alleugeriment breu després d'una revisió i retorn de la por"],
  myths=[("És imaginació: realment no sents res.","Les sensacions són reals. El problema és com s'interpreten i la por que generen."),("Un altre test acabarà amb la por.","La tranquil·litat dura poc i reforça el cercle de la comprovació. Per això el tractament treballa reduir-la.")],
  when="Quan la preocupació ocupa molt de temps, genera malestar, interfereix en la vida diària o provoca moltes visites o proves sense alleujament.",
  treatment="La TCC és el tractament amb més evidència: reinterpretar les sensacions, reduir les comprovacions i la recerca de tranquil·litat. Pot combinar-se amb coordinació entre el metge de família i salut mental. Mai no es descarta una revisió mèdica adequada.",
  family=["Escolta sense ridiculitzar, però evita donar tranquil·litat repetida: la reforça.","Anima'l a tenir un únic metge de referència.","Proposa activitats que el distreguin i li donin una vida plena."]),
 dict(slug="trastorns-del-son", title="Apnea, malsons i altres trastorns del son – ajuda", name="Altres trastorns del son (apnea, somnolència, malsons)", group="Son", icon="😴",
  summary="No tot és insomni: apnea, hipersòmnia, narcolèpsia, malsons i parasòmnies també afecten el descans.",
  what="A més de l'insomni, hi ha altres problemes del son que convé conèixer. L'apnea obstructiva fa que la respiració s'aturi breument durant la nit. La hipersòmnia i la narcolèpsia provoquen una somnolència diürna excessiva. Els malsons repetits poden aparèixer amb estrès o trauma. Les parasòmnies (caminar dormint, terrors nocturns) són més freqüents a la infància. Moltes tenen una causa física que cal valorar.",
  symptoms=["Cansament o son durant el dia tot i dormir moltes hores","Roncs forts, pauses respiratòries o despertar amb ofec","Mal de cap al matí, sequedat de boca","Malsons freqüents que angoixen o fan evitar dormir","Moviments o conductes estranyes durant el son (caminar, parlar, crits)","Atacs de son incontrolables durant el dia"],
  myths=[("Dormir poc és un símptoma de poca voluntat o de ser «gandul».","El son depèn de la salut i la fisiologia. Un cansament extrem pot ser un senyal mèdic."),("Els malsons només són fruit de sopar fort.","Poden relacionar-se amb estrès, trauma o medicació, i es poden tractar.")],
  when="Si la somnolència diürna et fa difícil conduir, treballar o estudiar, si algú et veu deixar de respirar mentre dorms, o si els malsons o els episodis nocturns són freqüents.",
  treatment="Depèn del trastorn. L'apnea es tracta amb mesures de vida i, de vegades, dispositius de pressió positiva (CPAP). Pot ser útil un estudi del son. Per als malsons hi ha tècniques com la teràpia d'assaig d'imatgeria. Cal una valoració mèdica; la higiene del son sola no n'hi ha prou.",
  family=["Si observes pauses respiratòries o roncs forts, anima'l a consultar.","Evita despertar bruscament una persona amb parasòmnies; protegeix-la de cops.","No bromegis amb el cansament: pot ser mèdic."]),
 dict(slug="trastorns-alimentaris-per-edats", title="Trastorns alimentaris per edats – símptomes i ajuda", name="Trastorns alimentaris per etapes de la vida", group="Alimentació", icon="🍎",
  summary="Com es poden manifestar els trastorns de la conducta alimentària a la infància, l'adolescència, l'edat adulta i la gent gran.",
  what="Els trastorns de la conducta alimentària (TCA) no tenen edat. Tot i que es detecten sobretot en l'adolescència, també apareixen en la infància, l'edat adulta i la gent gran, i sovint passen desapercebuts perquè no encaixen amb la imatge habitual. Detectar-los aviat millora molt el pronòstic.",
  symptoms=["Infància: menjar molt selectiu, por a vomitar o a ofegar-se, pèrdua de gana o de pes, escàs creixement; pot ser ARFID (trastorn per evitació/restricció de la ingesta d'aliments)","Adolescència: restricció i por a engreixar-se, atracons, vòmits o laxants, exercici compulsiu, evitar menjar en família, canvis d'humor","Adults: atracons amb pèrdua de control i culpa, dietes extremes, preocupació constant per pes i cos, ocultació; poden coexistir amb feina i família","Gent gran: pèrdua de pes o de gana sovint atribuïda a «l'edat», relacionada amb pèrdues, soledat, depressió o malaltia; risc de desnutrició","En qualsevol edat: obsessió pel pes i la figura, aïllament, canvis de comportament amb el menjar"],
  myths=[("Només afecten noies adolescents.","Afecten persones de totes les edats, gèneres i cossos. No cal estar molt prim/a per tenir un TCA."),("Els nens petits que no mengen «ja menjaran quan tinguin gana».","Quan és molt selectiu o hi ha pèrdua de pes o por intensa, cal consultar el pediatre."),("En la gent gran, perdre la gana és normal.","Pot ser un senyal de depressió, d'una malaltia o d'un TCA i convé valorar-ho.")],
  when="Si hi ha pèrdua de pes o de gana notable, atracons o vòmits, evitació de menjar, preocupació excessiva pel pes o canvis en el creixement. En infants i adolescents, consulta el pediatre o el CAP aviat.",
  treatment="Depèn de l'edat: en adolescents amb anorèxia, el tractament amb família (FBT) és de primera elecció. En adults, la TCC i altres psicoteràpies, amb seguiment mèdic i nutricional. En la gent gran, valoració mèdica integral. Sovint cal un equip multidisciplinari.",
  family=["Parla amb cura i sense culpabilitzar: evita comentar el pes o el cos.","Mantingues els àpats en família relaxats, sense forçar ni fer discussions.","Busca ajuda professional ràpidament; no esperis que «li passi»."])
]

GROUPS = ["Ansietat i relacionats","Estat d'ànim","Estrès i feina","Trauma i dol","Alimentació","Psicosis","Personalitat","Neurodesenvolupament","Addiccions","Son","Risc i crisi"]

# ---------- Revisió professional ----------
# Encara no hi ha cap professional revisor: la llista és buida i el web ho indica de manera visible.
# Quan n'hi hagi, afegeix-hi un diccionari per persona i torna a executar `python3 build/build.py`:
#   dict(name="Nom i cognoms", college="Col·legiat/da núm. XXXXX (COPC)", role="Psicòleg/psicòloga clínic/a",
#        date="novembre de 2026", scope="Fitxes de trastorns i guies")
# (després caldrà traduir al castellà i a l'anglès les cadenes noves: `python3 build/build.py --strict` les llista).
REVIEWERS = []

# Data de l'última revisió del contingut pels editors del web (no és una revisió professional).
CONTENT_UPDATED = "desembre de 2026"

# Data en què es van comprovar per última vegada els telèfons i serveis de «Trobar ajuda» a les webs oficials.
# Torna a comprovar-los cada sis mesos i actualitza aquesta data.
RESOURCES_CHECKED = "desembre de 2026"

# Quan toca tornar a revisar el contingut (com a mínim un cop l'any). Surt al peu de cada pàgina.
NEXT_REVIEW = "desembre de 2027"

# ---------- Consulta professional (captació de visites) ----------
# Buit: el web no ofereix visites pròpies. La pàgina «Parlar amb un professional» explica com trobar-ne
# i triar-ne un (sanitat pública i consulta privada), i les crides del web hi porten.
# Quan hi hagi un psicòleg o psicòloga general sanitari/ària (o especialista en psicologia clínica)
# col·legiat/da que atengui visites, omple-ho i torna a compilar: la pàgina passa a oferir «Demana una
# primera visita» amb els contactes, i les fitxes, els qüestionaris i la portada hi porten.
# Abans de publicar-ho, la consulta ha d'estar autoritzada com a centre sanitari i convé comprovar amb el
# COPC quines dades cal mostrar a la publicitat. Camps (tots opcionals menys name, role i college):
#   PRACTICE = dict(
#       name="Nom i cognoms", role="Psicòloga general sanitària", college="Col·legiada núm. 00000 (COPC)",
#       registry="Centre sanitari inscrit al registre de la Generalitat amb el núm. E00000000",
#       modes="En línia i presencial a Barcelona", languages="català, castellà i anglès",
#       first_visit="50 minuts", price="60 € per sessió",
#       phone="+34 600 000 000", email="consulta@exemple.cat", whatsapp="34600000000",
#       booking_url="https://cal.com/exemple/primera-visita",
#   )
# (les cadenes noves s'han de traduir: `python3 build/build.py --strict` les llista).
PRACTICE = {}

# ---------- Cercadors ----------
# False: totes les pàgines porten «noindex» i no es generen sitemap.xml ni robots.txt.
# True: les pàgines es poden indexar (menys la 404) i es genera sitemap.xml (amb les tres llengües), que s'envia
# des de Google Search Console.
# Activa-ho només quan el web estigui publicat i revisat, i les dades del titular siguin a l'avís legal.
INDEXABLE = False


# ---------- Fonts de cada fitxa ----------
# (títol de la font, URL, idioma de la pàgina). La primera és la font principal (es mostra sota «Què és»).
# Totes les URL s'han comprovat (resposta 200) i les referències amb DOI, a Crossref.
_N = "https://www.nhs.uk/mental-health/conditions/"
_NICE = "https://www.nice.org.uk/guidance/"
_WHO = "https://www.who.int/news-room/fact-sheets/detail/"
_NIMH = "https://www.nimh.nih.gov/health/"
_ML = "https://medlineplus.gov/spanish/"
_CS = "https://canalsalut.gencat.cat/ca/salut-a-z/"
SOURCES_BY_SLUG = {
 "ansietat-generalitzada": [("Canal Salut: Ansietat", _CS + "a/ansietat/", "ca"), ("NHS: Generalised anxiety disorder (GAD)", _N + "generalised-anxiety-disorder/overview/", "en"), ("NICE: Generalised anxiety disorder and panic disorder in adults (CG113)", _NICE + "cg113", "en"), ("OMS: Anxiety disorders", _WHO + "anxiety-disorders", "en")],
 "trastorn-de-panic": [("NHS: Panic disorder", _N + "panic-disorder/", "en"), ("NICE: Generalised anxiety disorder and panic disorder in adults (CG113)", _NICE + "cg113", "en"), ("NIMH: Panic Disorder: What You Need to Know", _NIMH + "publications/panic-disorder-when-fear-overwhelms", "en"), ("MedlinePlus: Trastorno de pánico", _ML + "panicdisorder.html", "es")],
 "ansietat-social": [("NHS: Social anxiety (social phobia)", _N + "social-anxiety/", "en"), ("NICE: Social anxiety disorder: recognition, assessment and treatment (CG159)", _NICE + "cg159", "en"), ("NIMH: Social Anxiety Disorder: What You Need to Know", _NIMH + "publications/social-anxiety-disorder-more-than-just-shyness", "en"), ("Canal Salut: Ansietat", _CS + "a/ansietat/", "ca")],
 "toc": [("Canal Salut: Trastorn obsessivocompulsiu (TOC)", _CS + "t/trastorn-obsessivocompulsiu-toc/", "ca"), ("NHS: Obsessive compulsive disorder (OCD)", _N + "obsessive-compulsive-disorder-ocd/overview/", "en"), ("NHS: Treatment of OCD", _N + "obsessive-compulsive-disorder-ocd/treatment/", "en"), ("NICE: Obsessive-compulsive disorder and body dysmorphic disorder: treatment (CG31)", _NICE + "cg31", "en"), ("NIMH: Obsessive-Compulsive Disorder (OCD)", _NIMH + "topics/obsessive-compulsive-disorder-ocd", "en")],
 "estres-posttraumatic": [("NHS: PTSD (post-traumatic stress disorder)", _N + "post-traumatic-stress-disorder-ptsd/overview/", "en"), ("NHS: Treatment of PTSD", _N + "post-traumatic-stress-disorder-ptsd/treatment/", "en"), ("NICE: Post-traumatic stress disorder (NG116)", _NICE + "ng116", "en"), ("NIMH: Traumatic Events and Post-Traumatic Stress Disorder (PTSD)", _NIMH + "topics/post-traumatic-stress-disorder-ptsd", "en"), ("MedlinePlus: Trastorno de estrés postraumático", _ML + "posttraumaticstressdisorder.html", "es")],
 "depressio": [("Canal Salut: Depressió", _CS + "d/depressio/", "ca"), ("OMS: Depressive disorder (depression)", _WHO + "depression", "en"), ("NICE: Depression in adults: treatment and management (NG222)", _NICE + "ng222", "en"), ("NHS: Depression in adults", _N + "clinical-depression/overview/", "en")],
 "trastorn-bipolar": [("Canal Salut: Trastorn bipolar", _CS + "t/trastorn-bipolar/", "ca"), ("OMS: Bipolar disorder", _WHO + "bipolar-disorder", "en"), ("NICE: Bipolar disorder: assessment and management (CG185)", _NICE + "cg185", "en"), ("NHS: Bipolar disorder", _N + "bipolar-disorder/overview/", "en")],
 "burnout": [("OMS: Burn-out an \"occupational phenomenon\": International Classification of Diseases", "https://www.who.int/news/item/28-05-2019-burn-out-an-occupational-phenomenon-international-classification-of-diseases", "en"), ("INSST: Síndrome de desgaste profesional (burnout)", "https://www.insst.es/noticias-insst/sindrome-de-desgaste-profesional-burnout", "es"), ("OMS: Doing What Matters in Times of Stress: An Illustrated Guide", "https://www.who.int/publications/i/item/9789240003927", "en")],
 "trastorns-alimentaris": [("NHS: Eating disorders", "https://www.nhs.uk/mental-health/feelings-symptoms-behaviours/behaviours/eating-disorders/overview/", "en"), ("NICE: Eating disorders: recognition and treatment (NG69)", _NICE + "ng69", "en"), ("NIMH: Eating Disorders", _NIMH + "topics/eating-disorders", "en"), ("MedlinePlus: Trastornos de la alimentación", _ML + "eatingdisorders.html", "es"), ("ACAB: Associació contra l'Anorèxia i la Bulímia", "https://www.acab.org", "ca"), ("Beat: Media guidelines for reporting on eating disorders", "https://beat.contentfiles.net/media/documents/Beat_Media_Guidelines_6Ib7ObA.pdf", "en")],
 "esquizofrenia": [("Canal Salut: Esquizofrènia", _CS + "e/esquizofrenia/", "ca"), ("OMS: Schizophrenia", _WHO + "schizophrenia", "en"), ("NICE: Psychosis and schizophrenia in adults: prevention and management (CG178)", _NICE + "cg178", "en"), ("NHS: Schizophrenia", _N + "schizophrenia/overview/", "en")],
 "trastorn-limit-personalitat": [("NHS: Borderline personality disorder", _N + "borderline-personality-disorder/", "en"), ("NHS: Treatment of borderline personality disorder", _N + "borderline-personality-disorder/treatment/", "en"), ("NICE: Borderline personality disorder: recognition and management (CG78)", _NICE + "cg78", "en"), ("NIMH: Borderline Personality Disorder", _NIMH + "topics/borderline-personality-disorder", "en"), ("MedlinePlus: Trastorno límite de la personalidad", "https://medlineplus.gov/spanish/ency/article/000935.htm", "es")],
 "tdah": [("Canal Salut: Trastorn per dèficit d'atenció i hiperactivitat (TDAH)", _CS + "t/tdah/", "ca"), ("NICE: Attention deficit hyperactivity disorder: diagnosis and management (NG87)", _NICE + "ng87", "en"), ("NHS: ADHD", "https://www.nhs.uk/conditions/attention-deficit-hyperactivity-disorder-adhd/", "en"), ("NIMH: Attention-Deficit/Hyperactivity Disorder (ADHD)", _NIMH + "topics/attention-deficit-hyperactivity-disorder-adhd", "en")],
 "trastorn-espectre-autista": [("Canal Salut: Autisme", _CS + "a/autisme/", "ca"), ("OMS: Autism", _WHO + "autism-spectrum-disorders", "en"), ("NICE: Autism spectrum disorder in adults: diagnosis and management (CG142)", _NICE + "cg142", "en"), ("NHS: Autism", "https://www.nhs.uk/conditions/autism/", "en")],
 "addiccions": [("OMS: Alcohol", _WHO + "alcohol", "en"), ("NIDA: Drug Misuse and Addiction", "https://nida.nih.gov/publications/drugs-brains-behavior-science-addiction/drug-misuse-addiction", "en"), ("MedlinePlus: Consumo de drogas y la adicción", _ML + "drugabuse.html", "es"), ("Plan Nacional sobre Drogas (Ministerio de Sanidad)", "https://pnsd.sanidad.gob.es", "es")],
 "insomni": [("NHS: Insomnia", "https://www.nhs.uk/conditions/insomnia/", "en"), ("Canal Salut: Son", _CS + "s/son/", "ca"), ("Riemann D i col.: European guideline for the diagnosis and treatment of insomnia. J Sleep Res 2017;26:675-700", "https://doi.org/10.1111/jsr.12594", "en"), ("Qaseem A i col.: Management of chronic insomnia disorder in adults (American College of Physicians). Ann Intern Med 2016;165:125-133", "https://doi.org/10.7326/M15-2175", "en"), ("MedlinePlus: Insomnio", _ML + "insomnia.html", "es")],
 "dol": [("Canal Salut: Dol", _CS + "d/dol/", "ca"), ("NHS: Get help with grief after bereavement or loss", "https://www.nhs.uk/mental-health/feelings-symptoms-behaviours/feelings-and-symptoms/grief-bereavement-loss/", "en"), ("MedlinePlus: Pérdida de un ser querido", _ML + "bereavement.html", "es")],
 "autolesions-suicidi": [("OMS: Suicide", _WHO + "suicide", "en"), ("NICE: Self-harm: assessment, management and preventing recurrence (NG225)", _NICE + "ng225", "en"), ("NHS: Self-harm", "https://www.nhs.uk/mental-health/feelings-symptoms-behaviours/behaviours/self-harm/", "en"), ("Ministerio de Sanidad: Línea 024 de atención a la conducta suicida", "https://www.sanidad.gob.es/linea024/home.htm", "es"), ("MedlinePlus: Suicidio", _ML + "suicide.html", "es"), ("Samaritans: Media guidelines for reporting suicide (2026)", "https://media.samaritans.org/documents/Media_Guidelines_2026_DIGITAL.pdf", "en")],
 "fobies": [("NHS: Phobias", _N + "phobias/overview/", "en"), ("NHS: Treatment of phobias", _N + "phobias/treatment/", "en"), ("NIMH: Specific Phobia", _NIMH + "statistics/specific-phobia", "en"), ("MedlinePlus: Fobias", _ML + "phobias.html", "es"), ("OMS: Anxiety disorders", _WHO + "anxiety-disorders", "en")],
 "tept-complex": [("NHS: PTSD (post-traumatic stress disorder), amb informació sobre el TEPT complex", _N + "post-traumatic-stress-disorder-ptsd/treatment/", "en"), ("NICE: Post-traumatic stress disorder (NG116)", _NICE + "ng116", "en"), ("Cloitre M i col.: Treatment of complex PTSD: results of the ISTSS expert clinician survey on best practices. J Trauma Stress 2011;24:615-627", "https://doi.org/10.1002/jts.20697", "en")],
 "ansietat-per-la-salut": [("NHS: Health anxiety", _N + "health-anxiety/", "en"), ("MedlinePlus: Trastorno de ansiedad por enfermedad", "https://medlineplus.gov/spanish/ency/article/001236.htm", "es")],
 "trastorns-del-son": [("NHS: Sleep apnoea", "https://www.nhs.uk/conditions/sleep-apnoea/", "en"), ("NHS: Narcolepsy", "https://www.nhs.uk/conditions/narcolepsy/", "en"), ("NICE: Obstructive sleep apnoea/hypopnoea syndrome and obesity hypoventilation syndrome (NG202)", _NICE + "ng202", "en"), ("Morgenthaler TI i col.: Position paper for the treatment of nightmare disorder in adults (American Academy of Sleep Medicine). J Clin Sleep Med 2018;14:1041-1055", "https://doi.org/10.5664/jcsm.7178", "en"), ("MedlinePlus: Apnea del sueño", _ML + "sleepapnea.html", "es")],
 "trastorns-alimentaris-per-edats": [("NICE: Eating disorders: recognition and treatment (NG69)", _NICE + "ng69", "en"), ("NHS: Eating disorders", "https://www.nhs.uk/mental-health/feelings-symptoms-behaviours/behaviours/eating-disorders/overview/", "en"), ("NIMH: Eating Disorders", _NIMH + "topics/eating-disorders", "en"), ("ACAB: Associació contra l'Anorèxia i la Bulímia", "https://www.acab.org", "ca")],
}
for _c in CONDITIONS:
    _c["sources"] = SOURCES_BY_SLUG[_c["slug"]]
assert set(SOURCES_BY_SLUG) == {c["slug"] for c in CONDITIONS}
