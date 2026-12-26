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
]
