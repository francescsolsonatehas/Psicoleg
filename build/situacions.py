# -*- coding: utf-8 -*-
"""Pàgines per situacions de la vida (en català; es tradueixen com la resta del web).

Cada situació: slug, icon, h1, title, desc, lead, normal (què és normal sentir), helps (què ajuda, HTML), when (quan demanar
ajuda), urgent (avís específic o ""), resources (HTML), related [(href, text)], sources [(títol, url, llengua)].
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
        title="Salut mental després de tenir un fill: tristesa postpart i depressió",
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
        title="Cuidar una persona malalta o dependent: cuida't tu també",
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
]
