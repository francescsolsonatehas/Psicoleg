# -*- coding: utf-8 -*-
"""Pàgines per situacions de la vida (en català; es tradueixen com la resta del web).

Cada situació: slug, icon, h1, title, desc, lead, normal (què és normal sentir), helps (què ajuda, HTML), when (quan demanar
ajuda), urgent (avís específic o ""), normal_note (opcional: substitueix la frase després de «normal»), resources (HTML), related [(href, text)], sources [(títol, url, llengua)].
Les pàgines són a l'arrel; els enllaços interns són relatius a l'arrel.
"""

WHO_STRESS = ("OMS: Doing What Matters in Times of Stress (guia il·lustrada)", "https://www.who.int/publications/i/item/9789240003927", "en")

SITUATIONS = [
    dict(
        slug="situacio-ruptura",
        icon="💔",
        h1="Quan s'acaba una relació",
        title="Una ruptura de parella: com fer-hi front",
        desc="Què és normal sentir després d'una ruptura, què t'ajuda a passar-la i quan convé demanar ajuda.",
        lead="Una ruptura pot fer molt de mal, encara que l'hagis decidit tu. És una pèrdua, i com qualsevol pèrdua demana temps.",
        normal=["Tristesa, ràbia, culpa o alleujament, de vegades tot alhora.",
                "Pensar-hi molt i repassar què va passar.",
                "Dormir malament, menjar menys o més, i costar-te concentrar-te.",
                "Sentir-te sol/a, encara que tinguis gent al voltant."],
        helps="""<ul>
    <li>Parla-ho amb persones de confiança. No cal que tinguin solucions: n'hi ha prou que t'escoltin.</li>
    <li>Mantén horaris de son, menjars i una mica de moviment cada dia.</li>
    <li>Posa distància si et fa mal: no cal mirar-ne les xarxes ni respondre de seguida.</li>
    <li>Evita l'alcohol i altres drogues per oblidar: alleugen una estona i després et fan sentir pitjor.</li>
    <li>Recupera coses que t'agradaven, encara que al principi costin. L'<a href="eines-tcc.html#activacio">activació conductual</a> t'hi pot ajudar.</li>
    <li>Si et vénen pensaments que no et deixen, prova el <a href="eines.html#pensaments">diari de pensaments</a>.</li>
  </ul>""",
        when=["Passen les setmanes i no millores, o cada cop estàs pitjor.",
              "No pots fer la feina, estudiar o cuidar-te.",
              "Beus o consumeixes més que abans per no pensar-hi.",
              "Penses que la vida no té sentit o en fer-te mal."],
        urgent='<div class="notice warn"><strong>Si la relació era violenta o tens por</strong>Truca al <a href="tel:016">016</a> (gratuït, 24 h; no surt a la factura, però pot quedar al registre del telèfon). Si hi ha perill ara, truca al <a href="tel:112">112</a>.</div>',
        resources="""<p>Si et costa sortir-ne, parla-ho amb el teu metge de família o amb un psicòleg. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</p>""",
        related=[("trastorns/dol.html", "Dol"), ("trastorns/depressio.html", "Depressió"), ("parlar-ne.html", "Com parlar-ne")],
        sources=[("NHS: Maintaining healthy relationships and mental wellbeing", "https://www.nhs.uk/every-mind-matters/lifes-challenges/maintaining-healthy-relationships-and-mental-wellbeing/", "en"),
                 ("Ministeri d'Igualtat: 016, atenció a les víctimes de violència contra les dones", "https://violenciagenero.igualdad.gob.es/informacion-3/recursos/telefono016/", "es"),
                 WHO_STRESS],
    ),
    dict(
        slug="situacio-feina",
        icon="💼",
        h1="Quan perds la feina",
        title="Perdre la feina: com cuidar la salut mental",
        desc="Com afecta perdre la feina, què et pot ajudar els primers dies i setmanes, on trobar suport i quan demanar ajuda.",
        lead="La feina no és només un sou: també dona horaris, companys i la sensació de ser útil. És normal que perdre-la et sacsegi.",
        normal=["Preocupació pels diners i pel futur.",
                "Vergonya, ràbia o sensació d'injustícia.",
                "Perdre la rutina i no saber què fer amb el temps.",
                "Dubtar de tu mateix/a."],
        helps="""<ul>
    <li>Mantén una rutina: llevar-te a una hora, sortir de casa i tenir algun objectiu cada dia.</li>
    <li>Fes una llista dels passos pràctics (inscripció com a demandant d'ocupació, prestacions, despeses) i fes-los d'un en un.</li>
    <li>Explica-ho a la gent propera. Amagar-ho sol fer-ho més pesat.</li>
    <li>Separa la teva vàlua de la feina: perdre-la no diu qui ets.</li>
    <li>Cuida el son i el moviment. Si l'angoixa és forta, prova la <a href="eines.html#respiracio">respiració guiada</a>.</li>
    <li>Planifica petites activitats que et donin plaer o sensació d'assoliment, amb l'<a href="eines-tcc.html#activacio">activació conductual</a>.</li>
  </ul>""",
        when=["La preocupació no et deixa dormir ni pensar en res més durant setmanes.",
              "Has deixat de fer coses i no surts de casa.",
              "Beus o consumeixes més que abans.",
              "Penses que ets una càrrega o en fer-te mal."],
        urgent="",
        resources="""<ul>
    <li><a href="https://serveiocupacio.gencat.cat/ca/inici/" rel="noopener">Servei d'Ocupació de Catalunya (SOC)</a>: inscripció, orientació i formació.</li>
    <li>Si tens deutes o problemes per pagar l'habitatge, demana orientació als serveis socials del teu ajuntament.</li>
    <li>Si et costa sortir-ne, parla-ho amb el teu metge de família. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
  </ul>""",
        related=[("trastorns/depressio.html", "Depressió"), ("trastorns/ansietat-generalitzada.html", "Ansietat generalitzada"), ("trastorns/burnout.html", "Burnout")],
        sources=[("NHS: Money worries and mental health", "https://www.nhs.uk/every-mind-matters/lifes-challenges/money-worries-mental-health/", "en"),
                 ("Servei d'Ocupació de Catalunya", "https://serveiocupacio.gencat.cat/ca/inici/", "ca"),
                 WHO_STRESS],
    ),
    dict(
        slug="situacio-examens",
        icon="📝",
        h1="Estrès pels exàmens",
        title="Estrès pels exàmens: consells per estudiar i calmar-te",
        desc="Com organitzar l'estudi, què fer amb els nervis abans i durant l'examen, i quan l'estrès ja és massa.",
        lead="Una mica de nervis t'ajuda a concentrar-te. Quan són massa, et bloquegen. Hi ha maneres d'abaixar-los.",
        normal=["Nervis, mal de panxa o dormir malament els dies abans.",
                "Por de quedar-te en blanc.",
                "Pensar que tothom ho porta millor que tu."],
        helps="""<ul>
    <li>Fes un calendari d'estudi realista i divideix la feina en trossos petits.</li>
    <li>Fes pauses curtes i regulars: estudiar hores seguides cansa i fa perdre concentració.</li>
    <li>Practica amb exàmens d'altres anys, amb el temps que tindràs.</li>
    <li>Dorm prou, sobretot la nit d'abans. Estudiar tota la nit sol empitjorar el resultat.</li>
    <li>Abans d'entrar, fes uns minuts de <a href="eines.html#respiracio">respiració guiada</a>. Si et bloqueges, respira a poc a poc i comença per la pregunta que et sembli més fàcil.</li>
    <li>Si et dius «suspendré segur», mira el pensament amb el <a href="eines.html#pensaments">diari de pensaments</a>: què ho demostra i què no?</li>
  </ul>""",
        when=["Els nervis no et deixen dormir, menjar o estudiar durant dies.",
              "Tens atacs de pànic.",
              "Et sents sense esperança o penses en fer-te mal."],
        urgent="",
        resources="""<ul>
    <li>Parla-ho amb la teva família, un professor o el servei d'orientació del teu centre.</li>
    <li>Si tens menys de 18 anys: <a href="tel:900202010">ANAR, 900 20 20 10</a> (gratuït, 24 h). Més recursos a <a href="joves.html">Per a joves</a>.</li>
    <li>Pares i mares: a <a href="familiars.html">Per a familiars</a> trobaràs com acompanyar.</li>
  </ul>""",
        related=[("trastorns/ansietat-generalitzada.html", "Ansietat generalitzada"), ("trastorns/trastorn-de-panic.html", "Trastorn de pànic"), ("joves.html", "Per a joves")],
        sources=[("NHS: Tips on preparing for exams", "https://www.nhs.uk/mental-health/children-and-young-adults/help-for-teenagers-young-adults-and-students/tips-on-preparing-for-exams/", "en"),
                 ("NHS: Help your child beat exam stress", "https://www.nhs.uk/mental-health/children-and-young-adults/advice-for-parents/help-your-child-beat-exam-stress/", "en"),
                 WHO_STRESS],
    ),
    dict(
        slug="situacio-maternitat",
        icon="🍼",
        h1="Després de tenir un fill",
        title="Depressió postpart i tristesa després de tenir un fill",
        desc="Diferència entre la tristesa dels primers dies i la depressió postpart, què ajuda i on demanar ajuda. També per a pares i parelles.",
        lead="Tenir un fill canvia la vida, el son i les relacions. Moltes persones se senten desbordades, i també pot passar als pares i a les parelles.",
        normal=["Plorar, estar irritable o ansiós/osa els primers dies després del part: sol passar en unes dues setmanes.",
                "Cansament i dubtes sobre si ho estàs fent bé.",
                "Necessitar ajuda i que et costi demanar-la."],
        helps="""<ul>
    <li>Accepta ajuda amb les tasques de casa, els àpats o perquè puguis dormir una estona.</li>
    <li>Explica com et sents a la teva parella o a algú de confiança.</li>
    <li>Menja i dorm tant com puguis, i surt a fer un tomb cada dia.</li>
    <li>No et comparis amb el que veus a les xarxes.</li>
    <li>Parla-ho amb la llevadora, el pediatre o el metge de família: estan acostumats a aquestes preguntes.</li>
  </ul>""",
        when=["La tristesa, l'ansietat o la irritabilitat duren més de dues setmanes o van a pitjor.",
              "No gaudeixes de res, et sents sense esperança o culpable tot el temps.",
              "Et costa cuidar-te o cuidar el nadó.",
              "Tens pensaments que et fan por."],
        urgent='<div class="notice warn"><strong>És urgent si</strong>penses en fer-te mal o en fer mal al nadó, o si veus canvis molt sobtats com confusió, idees estranyes o veure o sentir coses que no hi són. Truca al <a href="tel:112">112</a> o al <a href="tel:024">024</a> ara.</div>',
        resources="""<ul>
    <li>La teva llevadora o el teu CAP. Si cal, et poden derivar a una unitat de salut mental perinatal.</li>
    <li>A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
  </ul>""",
        related=[("trastorns/depressio.html", "Depressió"), ("trastorns/ansietat-generalitzada.html", "Ansietat generalitzada"), ("familiars.html", "Per a familiars")],
        sources=[("NHS: Postnatal depression", "https://www.nhs.uk/mental-health/conditions/postnatal-depression/", "en"),
                 ("NHS: Postpartum psychosis", "https://www.nhs.uk/mental-health/conditions/post-partum-psychosis/", "en"),
                 ("NICE: Antenatal and postnatal mental health (CG192)", "https://www.nice.org.uk/guidance/cg192", "en"),
                 ("Hospital Clínic de Barcelona: Unitat de Salut Mental Perinatal", "https://www.clinicbarcelona.org/ca/noticies/unitat/salud-mental-perinatal", "ca")],
    ),
    dict(
        slug="situacio-solitud",
        icon="🫂",
        h1="Quan et sents sol/a",
        title="Sentir-se sol: què fer amb la solitud",
        desc="La solitud no desitjada pot afectar la salut. Idees per connectar amb altres persones, a poc a poc, i on trobar companyia i suport.",
        lead="Et pots sentir sol/a envoltat de gent, o estar sol/a i sentir-te bé. El que fa mal és la solitud que no has triat.",
        normal=["Sentir que ningú no t'entén o que no tens amb qui parlar.",
                "Costar-te més fer el pas de quedar amb algú.",
                "Passar més hores a les pantalles i sentir-te pitjor."],
        helps="""<ul>
    <li>Fes un pas petit: envia un missatge a algú que fa temps que no veus.</li>
    <li>Busca un grup o una activitat que t'agradi. Si et fa vergonya, pots anar-hi el primer dia només a mirar.</li>
    <li>Ves a llocs on hi ha gent, com una biblioteca, un parc o un mercat, encara que no hi parlis.</li>
    <li>El voluntariat t'ajuda a connectar i et fa sentir útil.</li>
    <li>No ho vulguis fer tot alhora: posa't objectius petits.</li>
    <li>Prova <a href="pla.html">El meu pla</a> per triar un primer pas.</li>
  </ul>""",
        when=["La solitud ve amb tristesa, desànim o ansietat que no marxen.",
              "Has deixat de sortir de casa.",
              "Penses que a ningú no li importaria si no hi fossis."],
        urgent="",
        resources="""<ul>
    <li>Per parlar ara amb algú: Telèfon de l'Esperança, <a href="tel:717003717">717 003 717</a> (24 h), o Creu Roja Te Escucha, <a href="tel:900107917">900 107 917</a>. Tots dos són gratuïts. En trobaràs més a <a href="ajuda.html#parlar">Trobar ajuda</a>.</li>
    <li>El teu ajuntament i el teu CAP sovint coneixen activitats i grups de la zona.</li>
  </ul>""",
        related=[("trastorns/depressio.html", "Depressió"), ("trastorns/ansietat-social.html", "Ansietat social"), ("parlar-ne.html", "Com parlar-ne")],
        sources=[("NHS: Get help with loneliness", "https://www.nhs.uk/mental-health/feelings-symptoms-behaviours/feelings-and-symptoms/feeling-lonely/", "en"),
                 ("NHS Every Mind Matters: Loneliness", "https://www.nhs.uk/every-mind-matters/lifes-challenges/loneliness/", "en"),
                 ("OMS: Commission on Social Connection", "https://www.who.int/groups/commission-on-social-connection", "en")],
    ),
    dict(
        slug="situacio-cuidar",
        icon="🧡",
        h1="Quan cuides una persona",
        title="Cuidar un familiar malalt o dependent: cuida't",
        desc="Cuidar algú cansa i pot desgastar. Senyals que estàs al límit, què t'ajuda i on trobar suport com a persona cuidadora.",
        lead="Cuidar una persona que estimes és valuós, però també pot esgotar. Per poder cuidar, també t'has de cuidar tu.",
        normal=["Cansament, també quan descanses.",
                "Culpa per voler temps per a tu.",
                "Tristesa, ràbia o frustració, de vegades amb la persona que cuides.",
                "Deixar de veure amics i de fer coses que t'agradaven."],
        helps="""<ul>
    <li>Demana i accepta ajuda: de la família, dels amics i dels serveis socials.</li>
    <li>Reserva una estona per a tu cada setmana, encara que sigui curta.</li>
    <li>Parla amb altres persones cuidadores: hi ha grups de suport.</li>
    <li>Cuida el teu son, els àpats i el teu propi seguiment mèdic.</li>
    <li>Si estàs molt tens/a, prova la <a href="eines.html#relaxacio">relaxació muscular</a> o la <a href="eines.html#respiracio">respiració guiada</a>.</li>
  </ul>""",
        when=["Estàs esgotat/ada i no et recuperes.",
              "Et sents trist/a o sense esperança gairebé cada dia.",
              "Perds la paciència amb la persona que cuides i després et sents molt malament.",
              "Beus, consumeixes o prens pastilles per aguantar."],
        urgent="",
        resources="""<ul>
    <li>Els serveis socials del teu ajuntament: et poden informar d'ajudes, respir i grups per a persones cuidadores.</li>
    <li>Explica-ho al teu metge de família. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
    <li>Si la persona que cuides té un problema de salut mental, mira <a href="familiars.html">Per a familiars</a>.</li>
  </ul>""",
        related=[("trastorns/burnout.html", "Burnout"), ("trastorns/depressio.html", "Depressió"), ("familiars.html", "Per a familiars")],
        sources=[("Ajuntament de Barcelona: Ets cuidador o cuidadora? Recursos i serveis municipals", "https://www.barcelona.cat/infobarcelona/ca/ets-cuidador-o-cuidadora-coneix-els-recursos-i-serveis-municipals_42446.html", "ca"),
                 ("NHS Every Mind Matters: Supporting others", "https://www.nhs.uk/every-mind-matters/supporting-others/", "en"),
                 ("Royal College of Psychiatrists: Caring for someone with a mental illness", "https://www.rcpsych.ac.uk/patients-and-carers/treatments-and-wellbeing/caring-for-someone-with-a-mental-illness", "en")],
    ),
    dict(
        slug="situacio-assetjament",
        icon="🛡️",
        h1="Quan pateixes assetjament",
        title="Assetjament escolar, laboral o a internet: què fer",
        desc="Assetjament a l'escola, a la feina o a internet: com t'afecta, què pots fer, com guardar-ne proves i on demanar ajuda.",
        lead="Que algú t'humiliï, t'amenaci, t'exclogui o t'ataqui una vegada i una altra no és culpa teva i no ho has d'aguantar. Tens dret que s'aturi i a tenir suport.",
        normal=["Por, vergonya o ràbia, i ganes de no anar a l'escola o a la feina.",
                "Pensar que és culpa teva o que t'ho mereixes. No és així.",
                "Mal de panxa o de cap, dormir malament o estar sempre en alerta.",
                "Tancar-te i no voler explicar-ho a ningú."],
        normal_note="Són reaccions normals davant d'una situació que no ho és. Explicar-ho és el primer pas perquè s'aturi.",
        helps="""<ul>
    <li>Explica-ho a algú de confiança: la família, un amic, un professor o tutor, o algú de la feina. No ho has de portar sol/a.</li>
    <li>Guarda'n proves: dates, què va passar, qui hi era, i captures de pantalla dels missatges o publicacions.</li>
    <li>A internet, bloqueja i denuncia els perfils a la mateixa plataforma, i no responguis als atacs.</li>
    <li>A l'escola o l'institut, el centre ha d'actuar. Si ets familiar, comunica-ho al centre. També pots trucar o escriure a la USAV (més avall).</li>
    <li>A la feina, explica-ho per escrit a l'empresa i demana que s'apliqui el protocol contra l'assetjament, si n'hi ha. També pots parlar amb els representants dels treballadors, el servei de prevenció, un sindicat o un advocat laboralista.</li>
    <li>Busca llocs i persones amb qui et sentis bé, i cuida el son. Si l'angoixa és forta, prova la <a href="eines.html#respiracio">respiració guiada</a>.</li>
  </ul>""",
        when=["Fa temps que dura i et costa anar a l'escola o a la feina.",
              "Estàs trist/a o angoixat/ada, o dorms malament, gairebé cada dia.",
              "Ets mare, pare o tutor i veus canvis forts: no vol anar a classe, plora sovint, perd coses o té ferides que no explica.",
              "Et fas mal o penses que la vida no té sentit."],
        urgent='<div class="notice warn"><strong>Si et fan mal o t\'amenacen</strong>Si hi ha perill ara, truca al <a href="tel:112">112</a>. Si ets menor d\'edat, també pots trucar al <a href="tel:116111">116 111</a> (Infància Respon, gratuït, 24 h).</div>',
        resources="""<ul>
    <li><strong>A l'escola o l'institut:</strong> la USAV del Departament d'Educació, al <a href="tel:900923098">900 923 098</a> (de dilluns a divendres, de 8 a 18 h durant el curs) o pel xat de l'aplicació <a href="https://usav.educacio.gencat.cat/" rel="noopener">UsApps</a>.</li>
    <li><strong>Infants i adolescents:</strong> Fundació ANAR, al <a href="tel:900202010">900 20 20 10</a> (gratuït, 24 h).</li>
    <li><strong>A internet:</strong> el <a href="tel:017">017</a> d'INCIBE, gratuït i confidencial, cada dia de 8 a 23 h.</li>
    <li><strong>A la feina:</strong> la pàgina de Treball de la Generalitat sobre l'<a href="https://treball.gencat.cat/ca/informacio/preguntes_i_respostes/discriminacio-assetjament-sexual/" rel="noopener">assetjament a la feina</a> explica on pots acudir, també a la Inspecció de Treball.</li>
    <li>Si et costa refer-te, parla-ho amb el teu metge de família o amb un psicòleg. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
  </ul>""",
        related=[("joves.html", "Per a joves"), ("trastorns/ansietat-social.html", "Ansietat social"), ("trastorns/depressio.html", "Depressió")],
        sources=[("Departament d'Educació: Què cal fer davant d'un cas d'assetjament escolar", "https://educacio.gencat.cat/ca/arees-actuacio/alumnat/assetjament-escolar/que-cal-fer", "ca"),
                 ("XTEC: Unitat de Suport a l'Alumnat en situació de Violència (USAV)", "https://xtec.gencat.cat/ca/alumnat/violencies/usav/", "ca"),
                 ("Drets Socials: Infància Respon", "https://dretssocials.gencat.cat/ca/ambits_tematics/infancia_i_adolescencia/proteccio_a_la_infancia_i_ladolescencia/maltractaments_dinfants_i_adolescents/infancia_respon/", "ca"),
                 ("INCIBE: Te ayudamos (017)", "https://www.incibe.es/menores/ayuda", "es"),
                 ("Treball: Discriminació, assetjament sexual i assetjament moral a la feina (mobbing)", "https://treball.gencat.cat/ca/informacio/preguntes_i_respostes/discriminacio-assetjament-sexual/", "ca")],
    ),
    dict(
        slug="situacio-migracio",
        icon="🧳",
        h1="Quan has deixat el teu país",
        title="Migrar i salut mental: el dol migratori",
        desc="Començar de nou en un altre país comporta pèrdues. Què és normal sentir, què t'ajuda, el teu dret a la sanitat pública i quan demanar ajuda.",
        lead="Migrar pot ser una oportunitat, però també vol dir deixar enrere persones, llocs, la llengua i maneres de fer. Trobar-ho a faltar no és un fracàs: és part del canvi.",
        normal=["Enyorar la família, els amics, el menjar, el clima o la teva llengua.",
                "Sentir-te entre dos llocs: no acabar de ser ni d'aquí ni d'allà.",
                "Cansament i preocupació pels papers, la feina, l'habitatge o els diners.",
                "Sentir-te sol/a, o que la gent d'aquí no t'entén."],
        normal_note="De vegades se'n diu «dol migratori». És una reacció normal, no una malaltia, però si les dificultats s'acumulen pot arribar a pesar molt.",
        helps="""<ul>
    <li>Mantén el contacte amb les persones que estimes, i alhora dona't permís per fer vida aquí.</li>
    <li>Busca comunitat: persones del teu país, entitats d'acollida, grups de la teva cultura o religió, o activitats del barri.</li>
    <li>Conserva els costums que t'agraden (menjar, festes, música) i prova'n de nous al teu ritme.</li>
    <li>Aprendre la llengua obre portes, però no cal fer-ho tot de cop. El <a href="https://www.cpnl.cat/" rel="noopener">Consorci per a la Normalització Lingüística</a> fa cursos de català per a adults.</li>
    <li>Cuida el son i fes una mica d'activitat cada dia. Si l'angoixa és forta, prova la <a href="eines.html#respiracio">respiració guiada</a>.</li>
    <li>Si vas viure situacions molt dures abans o durant el viatge i et tornen al cap, demana ajuda: es pot tractar.</li>
  </ul>""",
        when=["Estàs trist/a o angoixat/ada gairebé cada dia durant setmanes.",
              "No dorms, tens mals de cap o de panxa que no marxen, o estàs sempre cansat/ada.",
              "Et tornen records, malsons o imatges de coses molt dures que vas viure.",
              "Beus o consumeixes més que abans, o penses en fer-te mal."],
        urgent="",
        resources="""<ul>
    <li><strong>Tens dret a la sanitat pública.</strong> Les persones estrangeres sense permís de residència també hi poden accedir si acrediten que viuen aquí, per exemple amb el certificat d'empadronament. Es demana al CAP; ho explica el <a href="https://catsalut.gencat.cat/ca/coneix-catsalut/acces-sistema-salut/qui-te-acces-al-sistema-sanitari-public/acces-per-a-les-persones-que-es-troben-en-situacions-especials-segons-reial-decret-1192-2012/" rel="noopener">CatSalut</a>.</li>
    <li>Si no parles bé la llengua, pregunta al CAP si hi ha mediació intercultural o interpretació.</li>
    <li>Els serveis socials del teu ajuntament et poden orientar sobre papers, habitatge, feina i entitats d'acollida.</li>
    <li>Si et costa sortir-ne, parla-ho amb el teu metge de família. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
  </ul>""",
        related=[("trastorns/dol.html", "Dol"), ("trastorns/estres-posttraumatic.html", "Estrès posttraumàtic"), ("trastorns/depressio.html", "Depressió")],
        sources=[("OMS: Refugee and migrant mental health", "https://www.who.int/news-room/fact-sheets/detail/refugee-and-migrant-mental-health", "en"),
                 ("CatSalut: Accés per a les persones estrangeres no registrades ni autoritzades a residir a Espanya", "https://catsalut.gencat.cat/ca/coneix-catsalut/acces-sistema-salut/qui-te-acces-al-sistema-sanitari-public/acces-per-a-les-persones-que-es-troben-en-situacions-especials-segons-reial-decret-1192-2012/", "ca"),
                 WHO_STRESS],
    ),
    dict(
        slug="situacio-jubilacio",
        icon="🌅",
        h1="Quan et jubiles",
        title="La jubilació: com cuidar la salut mental",
        desc="Jubilar-se és un gran canvi. Què és normal sentir, com trobar un nou ritme i noves activitats, i quan convé demanar ajuda.",
        lead="La jubilació pot portar llibertat i temps per a tu. També canvia la rutina, els contactes i la manera com et veus. És normal que costi una temporada trobar-hi el lloc.",
        normal=["Alleujament i ganes de fer coses, i alhora buidor o desorientació.",
                "Trobar a faltar els companys, la feina o sentir-te útil.",
                "Preocupació pels diners o per la salut.",
                "Canvis a casa: passar molt més temps amb la parella o la família."],
        helps="""<ul>
    <li>Fes-te una rutina: una hora per llevar-te, sortir de casa i alguna cosa prevista cada dia.</li>
    <li>Mantén els contactes i busca'n de nous: antics companys, amics, família, veïns. La solitud també afecta la salut.</li>
    <li>Busca activitats que et donin sentit: voluntariat, cursos, un casal, l'hort o cuidar els néts si et ve de gust, sense que sigui una obligació.</li>
    <li>Mou-te cada dia: caminar, ballar, nedar o fer gimnàstica en grup.</li>
    <li>Parla amb la parella o la família de com voleu organitzar el temps i l'espai.</li>
    <li>Si et costa trobar ganes de fer coses, l'<a href="eines-tcc.html#activacio">activació conductual</a> t'ajuda a planificar coses petites que et facin bé.</li>
  </ul>""",
        when=["Passen els mesos i et sents buit/da, trist/a o sense ganes de res.",
              "Has deixat de sortir i de veure gent.",
              "Beus més que abans.",
              "Penses que ja no serveixes per a res o que la vida no té sentit."],
        urgent="",
        resources="""<ul>
    <li>Els casals de gent gran i els centres cívics del teu municipi organitzen activitats, tallers i cursos. Pregunta-ho al teu ajuntament.</li>
    <li>A <a href="https://voluntariat.gencat.cat/" rel="noopener">voluntariat.gencat.cat</a> trobaràs propostes de voluntariat.</li>
    <li>Si et trobes malament, explica-ho al teu metge de família. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
  </ul>""",
        related=[("trastorns/depressio.html", "Depressió"), ("trastorns/insomni.html", "Insomni"), ("eines-tcc.html#activacio", "Activació conductual")],
        sources=[("OMS: Mental health of older adults", "https://www.who.int/news-room/fact-sheets/detail/mental-health-of-older-adults", "en"),
                 ("Mental Health Foundation: How to look after your mental health in later life", "https://www.mentalhealth.org.uk/explore-mental-health/publications/how-look-after-your-mental-health-later-life", "en"),
                 ("Generalitat de Catalunya: Voluntariat", "https://voluntariat.gencat.cat/", "ca")],
    ),
    dict(
        slug="situacio-malaltia",
        icon="🩺",
        h1="Quan tens una malaltia crònica",
        title="Malaltia crònica i salut mental: com afrontar-ho",
        desc="Viure amb diabetis, dolor crònic, una malaltia del cor o una altra malaltia llarga també afecta l'ànim. Què és normal, què ajuda i quan demanar ajuda.",
        lead="Un diagnòstic que no marxa canvia els plans i el dia a dia. És normal que t'afecti, i cuidar l'estat d'ànim també forma part de cuidar la malaltia.",
        normal=["Xoc, ràbia o tristesa quan et donen el diagnòstic, i també més endavant.",
                "Enyorar com estaves abans i fer el dol per les coses que ara et costen.",
                "Preocupació per les proves, els resultats o el futur.",
                "Cansament, i sentir que els altres no entenen com estàs."],
        normal_note="Són reaccions habituals. Adaptar-se a una malaltia llarga porta temps i sovint va a onades. La depressió és més freqüent quan es té una malaltia crònica, i també es pot tractar.",
        helps="""<ul>
    <li>Informa't de la teva malaltia en fonts fiables i pregunta els dubtes al teu equip sanitari. Apunta't les preguntes abans de la visita.</li>
    <li>Explica com et sents, no només els símptomes físics: l'estat d'ànim també es pot tractar.</li>
    <li>Demana ajuda pràctica a la família i als amics, per exemple perquè t'acompanyin a les visites o et facin encàrrecs.</li>
    <li>Dosifica l'energia: alterna activitat i descans, i adapta les coses que t'agraden en lloc de deixar-les.</li>
    <li>Parla amb altres persones que tenen la mateixa malaltia, per exemple en una associació de pacients.</li>
    <li>Si l'angoixa o el dolor et tensen, prova la <a href="eines.html#relaxacio">relaxació muscular</a> o la <a href="eines.html#respiracio">respiració guiada</a>.</li>
  </ul>""",
        when=["Et sents trist/a o sense ganes de res gairebé cada dia durant més de dues setmanes.",
              "La preocupació per la malaltia no et deixa dormir ni pensar en res més.",
              "Has deixat de prendre la medicació o d'anar a les visites perquè no pots més.",
              "Penses que la vida no té sentit o en fer-te mal."],
        urgent="",
        resources="""<ul>
    <li>El teu equip del CAP o l'especialista: explica'ls com estàs d'ànim. Et poden orientar o derivar. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
    <li>El <a href="https://canalsalut.gencat.cat/ca/sistema-salut/rol-ciutadania/participacio/programa-pacient-expert-catalunya" rel="noopener">Programa Pacient Expert Catalunya</a>: grups de nou sessions en què una persona amb la mateixa malaltia explica com la porta. Pregunta-ho al teu equip d'atenció primària.</li>
    <li>Les associacions de pacients de la teva malaltia ofereixen informació i grups de suport.</li>
  </ul>""",
        related=[("trastorns/depressio.html", "Depressió"), ("trastorns/ansietat-per-la-salut.html", "Ansietat per la salut"), ("trastorns/insomni.html", "Insomni")],
        sources=[("NICE: Depression in adults with a chronic physical health problem (CG91)", "https://www.nice.org.uk/guidance/cg91", "en"),
                 ("NHS Every Mind Matters: Health issues", "https://www.nhs.uk/every-mind-matters/lifes-challenges/health-issues/", "en"),
                 ("Mental Health Foundation: Long-term physical conditions and mental health", "https://www.mentalhealth.org.uk/explore-mental-health/a-z-topics/long-term-physical-conditions-and-mental-health", "en"),
                 ("Canal Salut: Programa Pacient Expert Catalunya", "https://canalsalut.gencat.cat/ca/sistema-salut/rol-ciutadania/participacio/programa-pacient-expert-catalunya", "ca")],
    ),
    dict(
        slug="situacio-dol-suicidi",
        icon="🕯️",
        h1="Quan has perdut algú per suïcidi",
        title="Dol per suïcidi: suport per a familiars i amics",
        desc="Perdre algú per suïcidi: què és normal sentir, què t'ajuda, com parlar-ne amb els infants i on trobar suport.",
        lead="La mort per suïcidi d'una persona estimada és un cop molt fort. No hi ha una manera correcta de viure-ho, i no ho has de passar sol/a.",
        normal=["Xoc, incredulitat i la pregunta «per què?» una vegada i una altra.",
                "Culpa, i pensar què hauries pogut fer diferent. No és culpa teva.",
                "Ràbia, també cap a la persona que ha mort, i després sentir-te malament per haver-la sentit.",
                "Imatges o records que tornen sense voler, sobretot si vas trobar la persona.",
                "Vergonya o ganes d'amagar com va morir, i notar que la gent no sap què dir-te."],
        normal_note="Són reaccions habituals en un dol per suïcidi. El dol no segueix cap calendari, i pot passar molt de temps abans que pesi menys.",
        helps="""<ul>
    <li>Parla de la persona i de com va morir amb qui et faci sentir segur/a. Posar-hi paraules ajuda, i no cal amagar la paraula «suïcidi».</li>
    <li>Accepta ajuda pràctica: menjars, tràmits, cuidar els infants. Hi pot haver tràmits policials i judicials que fan aquells dies encara més durs: pots demanar que t'expliquin cada pas.</li>
    <li>Als infants i adolescents, explica'ls la veritat amb paraules adaptades a l'edat, i deixa'ls fer preguntes. Assabentar-se'n per una altra via els fa més mal.</li>
    <li>Prepara't per a les dates difícils, com aniversaris i festes: decideix amb qui les vols passar i què t'ajudarà.</li>
    <li>Cuida el son, el menjar i una mica de moviment. Evita l'alcohol per adormir el dolor.</li>
    <li>Els grups de suport amb altres supervivents, persones que també han perdut algú per suïcidi, ajuden molta gent a sentir-se menys sola.</li>
  </ul>""",
        when=["Passen els mesos i el dolor no afluixa, o cada cop estàs pitjor.",
              "Les imatges o els records et desperten a la nit o t'envaeixen durant el dia.",
              "No pots fer la feina, estudiar o cuidar-te, o beus més per aguantar.",
              "Tu també penses en morir o en fer-te mal. Pot passar després d'un suïcidi, i té ajuda."],
        urgent='<p class="content-note"><span aria-hidden="true">ⓘ</span> Aquesta pàgina parla de la mort per suïcidi d\'una persona estimada, sense descriure mètodes. Si et remou, pots fer una pausa o anar a <a href="calma.html">Calma\'t ara</a>.</p><div class="notice warn"><strong>Si tu també penses en el suïcidi</strong>Truca al <a href="tel:024">024</a>: és gratuït, funciona 24 h i també atén familiars i persones properes. Si hi ha perill ara, truca al <a href="tel:112">112</a>.</div>',
        resources="""<ul>
    <li><strong>Línia 024:</strong> per a qualsevol persona amb pensaments de suïcidi, i també per als seus familiars i persones properes. Gratuïta, 24 h.</li>
    <li><strong>Després del Suïcidi – Associació de Supervivents (DSAS):</strong> entitat feta per supervivents, amb grups de suport conduïts per persones que ja han fet aquest dol. Informació a <a href="https://dsas.org/ca/" rel="noopener">dsas.org</a>.</li>
    <li><strong>Telèfon de l'Esperança:</strong> <a href="tel:717003717">717 003 717</a> (24 h), per parlar amb algú.</li>
    <li>Parla-ho amb el teu metge de família: et pot derivar a un psicòleg o al centre de salut mental. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
  </ul>""",
        related=[("trastorns/dol.html", "Dol"), ("trastorns/autolesions-suicidi.html", "Autolesions i pensaments suïcides"), ("trastorns/estres-posttraumatic.html", "Estrès posttraumàtic")],
        sources=[("Govern del Regne Unit: Help is at Hand, suport després d'una mort per suïcidi", "https://www.gov.uk/guidance/support-after-someone-may-have-died-by-suicide", "en"),
                 ("DSAS: Després del Suïcidi – Associació de Supervivents", "https://dsas.org/ca/", "ca"),
                 ("Ministeri de Sanitat: Línia 024 d'atenció a la conducta suïcida", "https://www.sanidad.gob.es/linea024/home.htm", "es")],
    ),
    dict(
        slug="situacio-perdua-embaras",
        icon="🤍",
        h1="Quan perds un embaràs o un nadó",
        title="Perdre un embaràs o un nadó: el dol perinatal",
        desc="Després d'un avortament espontani, una mort perinatal o una interrupció per motius mèdics: què és normal sentir, què ajuda i on trobar suport.",
        lead="Perdre un embaràs, sigui quina sigui la setmana, pot ser perdre un fill i un futur que ja imaginaves. Cada persona ho viu a la seva manera, i el dol és real encara que l'entorn no sempre el reconegui.",
        normal=["Tristesa profunda, sensació de buit o plor que arriba sense avisar.",
                "Culpa, i preguntar-te si podies haver fet alguna cosa. Sovint la causa és un problema en com es desenvolupava l'embaràs, no res que hagis fet.",
                "Dolor en veure embarassades o nadons.",
                "Por davant d'un embaràs nou.",
                "Que la parella també faci el dol, però d'una altra manera o en un altre moment."],
        normal_note="Són reaccions habituals després d'una pèrdua. El dol perinatal no té calendari, i amb temps i suport sol anar pesant menys.",
        helps="""<ul>
    <li>Pren-te el temps que necessitis. El cos també s'ha de recuperar: segueix les indicacions de la llevadora o del metge.</li>
    <li>Si la pèrdua és més avançada, pots decidir si vols veure el nadó, posar-li nom o guardar-ne records, com una ecografia o una foto. No hi ha decisions correctes ni equivocades.</li>
    <li>Demana que t'expliquin què ha passat i què pot significar per a un altre embaràs, si en vols un.</li>
    <li>Digues a l'entorn què necessites. Frases com «ja en tindreu un altre» fan mal encara que es diguin amb bona intenció, i ho pots dir.</li>
    <li>Parleu-ne en parella, respectant que cadascú ho viu al seu ritme.</li>
    <li>Busca altres famílies que hagin passat per una pèrdua: els grups de suport de les associacions ajuden a no sentir-se sol/a.</li>
  </ul>""",
        when=["Passen les setmanes i la tristesa o l'angoixa no afluixen.",
              "Les imatges del que va passar tornen sense voler, tens malsons o evites tot el que t'ho recorda.",
              "En un embaràs nou, l'angoixa no et deixa viure'l.",
              "Et costa fer la vida de cada dia, o penses que la vida no té sentit."],
        urgent='<div class="notice warn"><strong>Si tens símptomes físics forts</strong>Si sagnes molt, tens un dolor fort a la panxa o a l\'espatlla, o et mareges o et desmaies, truca al <a href="tel:112">112</a>. Per a dubtes sobre la recuperació, truca al <a href="tel:061">061</a> o a la teva llevadora.</div>',
        resources="""<ul>
    <li><strong>La teva llevadora o l'<a href="https://ics.gencat.cat/ca/Ciutadania/ap/assir/" rel="noopener">ASSIR</a></strong> (atenció a la salut sexual i reproductiva) i el teu metge de família: t'acompanyen en la recuperació i et poden derivar a un psicòleg. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
    <li><strong>Petits amb Llum:</strong> associació de famílies que han perdut un fill durant l'embaràs o després del part. Ofereix suport i informació a <a href="https://www.petitsambllum.org/ca/" rel="noopener">petitsambllum.org</a>.</li>
    <li><strong>Umamanita:</strong> associació de suport en la mort i el dol perinatal, amb informació per a famílies a <a href="https://www.umamanita.es/" rel="noopener">umamanita.es</a> (en castellà).</li>
  </ul>""",
        related=[("trastorns/dol.html", "Dol"), ("trastorns/depressio.html", "Depressió"), ("trastorns/estres-posttraumatic.html", "Estrès posttraumàtic")],
        sources=[("NHS: Miscarriage", "https://www.nhs.uk/conditions/miscarriage/", "en"),
                 ("Departament de Salut: Guia d'acompanyament en el dol perinatal (per a professionals)", "https://canalsalut.gencat.cat/web/.content/_Vida_saludable/Etapes_de_la_vida/final-vida/cures-palliatives/documentacio/professionals/dol_perinatal_cat.pdf", "ca"),
                 ("Petits amb Llum", "https://www.petitsambllum.org/ca/", "ca"),
                 ("Umamanita: Apoyo en la muerte y el duelo perinatal", "https://www.umamanita.es/", "es")],
    ),
    dict(
        slug="situacio-violencia-masclista",
        icon="💜",
        h1="Quan pateixes violència masclista",
        title="Violència masclista: reconèixer-la i demanar ajuda",
        desc="Si et controlen, t'humilien, t'amenacen o et fan mal pel fet de ser dona: com reconèixer la violència masclista i on demanar ajuda, les 24 hores.",
        lead="La violència masclista no és només que et peguin. També és controlar-te, humiliar-te, aïllar-te, amenaçar-te, obligar-te a fer coses sexuals o controlar els teus diners. No és culpa teva, i hi ha ajuda gratuïta i confidencial.",
        normal=["Confusió, i dubtar de tu mateixa: «potser exagero».",
                "Culpa o vergonya, com si ho haguessis provocat. La responsabilitat és sempre de qui exerceix la violència.",
                "Por, i estar sempre en alerta per no provocar una reacció.",
                "Sentiments barrejats: estimar la persona i alhora tenir-li por.",
                "Angoixa, tristesa, mal de cap o d'estómac, i dormir malament."],
        normal_note="Són reaccions habituals davant d'una situació que no és normal. Pots trucar només per informar-te i decidir després, al teu ritme.",
        helps="""<ul>
    <li>Parla-ho amb algú de confiança i, si pots, pacteu una paraula o un senyal per demanar ajuda.</li>
    <li>Truca al 900 900 120 o al 016 per informar-te, encara que no sàpigues què vols fer. Són gratuïts i confidencials.</li>
    <li>Guarda en un lloc segur, o amb algú de confiança, els documents importants, una mica de diners, unes claus i els telèfons que necessitis.</li>
    <li>Si ho pots fer sense risc, guarda'n proves: missatges, fotos de les lesions, informes mèdics i dates.</li>
    <li>Protegeix el mòbil si ho pots fer sense risc: canvia les contrasenyes, revisa quines aplicacions comparteixen la teva ubicació i esborra les trucades i les pàgines que no vulguis que es vegin. Tingues en compte que l'agressor podria notar els canvis i que, en canviar coses, també es poden perdre proves.</li>
    <li>Esborrar l'historial ajuda, però si creus que algú et vigila el mòbil o els comptes, és més segur buscar informació des d'un altre dispositiu, com un ordinador de la biblioteca o el mòbil d'una persona de confiança.</li>
    <li>Si algú pot veure la pantalla, fes servir el botó «Sortida ràpida» d'aquesta pàgina, o prem Esc dues vegades.</li>
  </ul>""",
        when=["Tens por de la teva parella o exparella, o de com reaccionarà.",
              "Et controla el mòbil, els diners, la roba o amb qui et veus.",
              "T'aïlla de la família o de les amistats.",
              "T'ha empès, pegat o obligat a fer alguna cosa que no volies, encara que hagi estat una sola vegada."],
        urgent='<div class="notice warn"><strong>Si ara estàs en perill</strong>Truca al <a href="tel:112">112</a>. Per parlar-ne a qualsevol hora: <a href="tel:900900120">900 900 120</a> o <a href="tel:016">016</a>, gratuïts i confidencials.</div>',
        resources="""<ul>
    <li><strong>Línia d'atenció a les dones en situació de violència:</strong> <a href="tel:900900120">900 900 120</a>, de la Generalitat. Gratuïta, confidencial i 24 h tots els dies, també per correu electrònic. Atén qualsevol forma de violència contra les dones.</li>
    <li><strong>016:</strong> servei estatal d'informació i atenció, gratuït i 24 h. No surt a la factura, però pot quedar al registre del telèfon.</li>
    <li><strong>SIAD i SIE:</strong> els serveis d'informació i atenció a les dones (SIAD) del teu ajuntament o consell comarcal t'informen i t'orienten. Els serveis d'intervenció especialitzada (SIE) ofereixen atenció gratuïta per recuperar-se, a les dones i també als seus fills i filles.</li>
    <li><strong>Mossos d'Esquadra:</strong> si vols denunciar, a qualsevol comissaria. Si hi ha perill, al 112.</li>
    <li>Per refer-te, també pots parlar amb el teu metge de família o amb un psicòleg. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
  </ul>""",
        related=[("trastorns/estres-posttraumatic.html", "Estrès posttraumàtic"), ("trastorns/tept-complex.html", "TEPT complex"), ("situacio-ruptura.html", "Quan s'acaba una relació")],
        sources=[("Interior: Serveis i recursos d'atenció en violència masclista", "https://interior.gencat.cat/ca/arees_dactuacio/seguretat/violencia_masclista/que_puc_fer_si_pateixo_violencia_masclista/serveis_i_recursos_atencio_en_violencia_masclista/", "ca"),
                 ("Departament d'Igualtat i Feminisme: Davant les violències masclistes, actuem", "https://igualtat.gencat.cat/ca/actualitat/campanyes/davant-les-violencies-masclistes-actuem/", "ca"),
                 ("Ministeri d'Igualtat: 016, atenció a les víctimes de violència contra les dones", "https://violenciagenero.igualdad.gob.es/informacion-3/recursos/telefono016/", "es"),
                 ("OMS: Violence against women (fitxa informativa)", "https://www.who.int/news-room/fact-sheets/detail/violence-against-women", "en"),
                 ("NNEDV Safety Net: Herramientas para una navegación más segura", "https://www.techsafety.org/s/NNEDV_Tools-for-Safer-Browsing-SP.pdf", "es")],
    ),
    dict(
        slug="situacio-lgbti",
        icon="🌈",
        h1="Ser LGBTI+ i cuidar la salut mental",
        title="Persones LGBTI+: salut mental, discriminació i suport",
        desc="Ser lesbiana, gai, bisexual, trans, intersexual o no binari no és un trastorn. Com afecten el rebuig i la discriminació, què ajuda i on trobar suport.",
        lead="Ser LGBTI+ no és cap problema de salut mental. El que sí que pot fer mal és el rebuig, la discriminació o haver d'amagar qui ets.",
        normal=["Por del rebuig en explicar-ho a la família, a les amistats o a la feina.",
                "Cansament d'amagar-te o d'estar sempre pendent de com reaccionarà la gent.",
                "Tristesa, ràbia o por després de comentaris, burles o agressions.",
                "Dubtes sobre la teva orientació o identitat. És normal, i no cal tenir-ho tot clar."],
        normal_note="Són reaccions comprensibles davant del rebuig o la discriminació. No vénen de ser LGBTI+, sinó de com et tracten.",
        helps="""<ul>
    <li>Busca persones i espais on puguis ser tu: amistats, col·lectius o grups de joves LGBTI+.</li>
    <li>Explica-ho quan i a qui vulguis, al teu ritme. Si tens por d'una mala reacció a casa, pensa abans en qui et pots recolzar.</li>
    <li>Si vas a un psicòleg, ha de respectar la teva orientació i la teva identitat. Ho pots preguntar abans de començar.</li>
    <li>Desconfia de qualsevol «teràpia» que vulgui canviar la teva orientació o identitat: fan mal i la llei les prohibeix a tot l'Estat.</li>
    <li>Si pateixes discriminació o una agressió LGBTI-fòbica, guarda'n proves i explica-ho a un servei SAI: t'assessoren i t'acompanyen.</li>
    <li>Cuida el son, el moviment i les coses que t'agraden. Si l'angoixa és forta, prova la <a href="eines.html#respiracio">respiració guiada</a>.</li>
  </ul>""",
        when=["Fa setmanes que estàs trist/a, angoixat/ada o sense ganes de res.",
              "Et fas mal, o beus o consumeixes per aguantar.",
              "A casa t'han rebutjat o tens por de quedar-te sense lloc on viure.",
              "Penses que la vida no té sentit."],
        urgent='<div class="notice warn"><strong>Si t\'agredeixen o t\'amenacen</strong>Si hi ha perill ara, truca al <a href="tel:112">112</a>. Si ets menor d\'edat i et maltracten, també pots trucar al <a href="tel:116111">116 111</a> (Infància Respon, gratuït, 24 h).</div>',
        resources="""<ul>
    <li><strong>Xarxa SAI LGBTI:</strong> més de cent punts d'atenció arreu de Catalunya que informen, acompanyen i assessoren davant la discriminació. Busca el més proper a la <a href="https://igualtat.gencat.cat/ca/ambits-dactuacio/lgbti/xarxa-sai/" rel="noopener">llista de la Xarxa SAI</a>.</li>
    <li><strong>Trànsit (Institut Català de la Salut):</strong> servei públic de salut per a persones trans i no binàries, amb vuit punts a Catalunya. S'hi accedeix per correu electrònic, sense derivació. Informació a la <a href="https://ics.gencat.cat/ca/Ciutadania/ap/assir/serveis/unitat-de-transit/" rel="noopener">web de l'ICS</a>.</li>
    <li><strong>Línia 024:</strong> si tens pensaments de suïcidi. Gratuïta, 24 h.</li>
    <li>Per parlar del que sents, el teu metge de família o un psicòleg. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
  </ul>""",
        related=[("joves.html", "Per a joves"), ("trastorns/depressio.html", "Depressió"), ("parlar-ne.html", "Com parlar-ne")],
        sources=[("NHS: Mental health support if you're lesbian, gay, bisexual or trans (LGBTQ+)", "https://www.nhs.uk/mental-health/advice-for-life-situations-and-events/mental-health-support-if-you-are-gay-lesbian-bisexual-lgbtq/", "en"),
                 ("Departament d'Igualtat i Feminisme: LGBTI+", "https://igualtat.gencat.cat/ca/ambits-dactuacio/lgbti/", "ca"),
                 ("Institut Català de la Salut: Unitat de Trànsit", "https://ics.gencat.cat/ca/Ciutadania/ap/assir/serveis/unitat-de-transit/", "ca"),
                 ("BOE: Llei 4/2023, article 17 (prohibició de les teràpies de conversió)", "https://www.boe.es/buscar/act.php?id=BOE-A-2023-5366", "es")],
    ),
    dict(
        slug="situacio-joc-pantalles",
        icon="🎲",
        h1="Quan el joc o les pantalles es fan un problema",
        title="Apostes, videojocs i pantalles: quan és un problema",
        desc="Apostes, videojocs o mòbil: senyals que s'ha convertit en un problema, què pots fer tu o la família i on trobar ajuda.",
        lead="Jugar o fer servir pantalles no és dolent en si. Passa a ser un problema quan perds el control, quan ocupa el lloc d'altres coses importants o quan continues malgrat el mal que et fa.",
        normal=["Vergonya o culpa pels diners o el temps perduts, i ganes d'amagar-ho.",
                "Ganes de tornar a jugar per recuperar el que has perdut.",
                "Nervis o mal humor quan no pots jugar o connectar-te.",
                "Si ets familiar: ràbia, por o desconfiança, i no saber què fer."],
        normal_note="Són reaccions habituals, i el problema té tractament. Com més aviat demanis ajuda, més fàcil serà.",
        helps="""<ul>
    <li>Posa't límits clars de diners i de temps abans de començar, i apunta el que gastes.</li>
    <li>Si apostes, pots demanar l'autoprohibició: a Catalunya, per als casinos, els bingos i els salons de joc; a tot l'Estat, també per al joc en línia (més avall t'expliquem on).</li>
    <li>Treu les aplicacions d'apostes del mòbil i, si cal, deixa durant un temps el control dels diners a algú de confiança.</li>
    <li>Amb les pantalles, deixa el mòbil fora de l'habitació a la nit, i fes sense pantalles els àpats i l'última estona abans de dormir.</li>
    <li>Omple el temps amb altres coses que t'agradin, sobretot amb gent i a l'aire lliure.</li>
    <li>Si ets familiar, parla-ne amb calma en un bon moment, sense encobrir-ho ni deixar-li diners: segons Canal Salut, això fa que el problema continuï. Busca ajuda també per a tu.</li>
  </ul>""",
        when=["Apostes més del que volies, o tornes a jugar per recuperar el que has perdut.",
              "Menteixes sobre el que jugues o gastes, o has demanat diners per jugar.",
              "Deixes de dormir, d'estudiar, de treballar o de veure gent per jugar o estar connectat/ada.",
              "Ho has intentat deixar o reduir i no pots."],
        urgent='<div class="notice warn"><strong>Si els deutes o el joc et fan pensar en morir</strong>Truca al <a href="tel:024">024</a> (gratuït, 24 h). Si hi ha perill ara, truca al <a href="tel:112">112</a>.</div>',
        resources="""<ul>
    <li><strong>Línia Verda:</strong> <a href="tel:900900540">900 900 540</a>, gratuïta i 24 h tots els dies. Atén consultes sobre el joc i les pantalles, i també sobre drogues, de la persona afectada o de la família.</li>
    <li><strong>Metge de família:</strong> et pot derivar a una unitat especialitzada en joc patològic i altres addiccions comportamentals. A <a href="trobar-centres.html">Centres a prop teu</a> trobaràs el teu CAP.</li>
    <li><strong>Autoprohibició:</strong> el registre català per als casinos, els bingos i els salons de joc s'explica a la pàgina <a href="https://canalsalut.gencat.cat/ca/salut-a-z/j/joc-patologic/on-adrecar-vos/index.html" rel="noopener">On adreçar-vos</a> de Canal Salut. Per a tot l'Estat i el joc en línia hi ha el <a href="https://www.ordenacionjuego.es/participantes-juego/juego-seguro/rgiaj" rel="noopener">RGIAJ</a>.</li>
    <li><strong>Grups d'ajuda mútua:</strong> Jugadors Anònims i l'associació Fora de Joc, que també trobaràs a la mateixa pàgina de Canal Salut.</li>
    <li><strong>Infants i adolescents:</strong> Canal Salut té <a href="https://canalsalut.gencat.cat/ca/vida-saludable/salut-benestar-digital/infancia-adolescencia/" rel="noopener">recomanacions sobre les pantalles</a> per a famílies.</li>
  </ul>""",
        related=[("trastorns/addiccions.html", "Addiccions i consum problemàtic"), ("joves.html", "Per a joves"), ("trastorns/insomni.html", "Insomni i problemes de son")],
        sources=[("Canal Salut: Joc patològic, on adreçar-vos", "https://canalsalut.gencat.cat/ca/salut-a-z/j/joc-patologic/on-adrecar-vos/index.html", "ca"),
                 ("Canal Salut: Línia Verda", "https://canalsalut.gencat.cat/ca/salut-a-z/d/drogues-addiccions-comportamentals/busques-ajuda/linia-verda/", "ca"),
                 ("Canal Salut: Salut i benestar digital en la infància i l'adolescència", "https://canalsalut.gencat.cat/ca/vida-saludable/salut-benestar-digital/infancia-adolescencia/", "ca"),
                 ("OMS: Gambling (fitxa informativa, 2024)", "https://www.who.int/news-room/fact-sheets/detail/gambling", "en"),
                 ("OMS: Addictive behaviours: gaming disorder", "https://www.who.int/news-room/questions-and-answers/item/addictive-behaviours-gaming-disorder", "en"),
                 ("Dirección General de Ordenación del Juego: RGIAJ (autoprohibición)", "https://www.ordenacionjuego.es/participantes-juego/juego-seguro/rgiaj", "es")],
    ),
]
