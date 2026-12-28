# -*- coding: utf-8 -*-
"""Guies de preguntes freqüents abans de demanar una visita (en català; es tradueixen com la resta del web).

Cada guia: slug, h1, title, desc, lead, toc [(id, text)], body (HTML), sources [(títol, url, llengua)].
Els enllaços interns són relatius a l'arrel (les guies són a l'arrel, com professional.html).
"""

GUIDES = [
    dict(
        slug="psicoleg-o-psiquiatre",
        icon="🧑‍⚕️",
        h1="Psicòleg o psiquiatre: qui fa què?",
        title="Psicòleg o psiquiatre: diferències i a qui anar",
        desc="Què fa un psicòleg, un psiquiatre i el metge de família, qui pot receptar medicaments i a qui anar segons el que et passa.",
        lead="Tots dos tracten la salut mental, però tenen una formació diferent i fan coses diferents. Sovint treballen junts.",
        toc=[("qui-fa-que", "Qui fa què"), ("diferencies", "Les diferències, d'un cop d'ull"), ("a-qui-anar", "A qui anar"),
             ("altres-noms", "Psicoterapeuta, coach i altres noms"), ("junts", "Treballar junts")],
        body="""
  <h2 id="qui-fa-que">Qui fa què</h2>
  <div class="grid grid-3">
    <div class="card"><h3>Psicòleg/òloga sanitari/ària</h3><p>Ha estudiat Psicologia i té una titulació sanitària: el màster de psicòleg general sanitari o l'especialitat en psicologia clínica (PIR). Avalua el que et passa i fa psicoteràpia: t'ajuda a entendre-ho i a canviar maneres de pensar i de fer que mantenen el malestar.</p><p class="muted">No recepta medicaments.</p></div>
    <div class="card"><h3>Psiquiatre/a</h3><p>És metge/essa especialista en psiquiatria (MIR). Diagnostica, valora si cal medicació, la recepta i en fa el seguiment. També pot fer psicoteràpia.</p><p class="muted">Sovint atén els problemes més greus o els que necessiten medicació.</p></div>
    <div class="card"><h3>Metge/essa de família</h3><p>És la porta d'entrada a la sanitat pública. Pot atendre problemes lleus o moderats, receptar alguns medicaments i derivar-te al centre de salut mental (CSMA per a adults, CSMIJ per a infants i joves).</p><p class="muted">El trobaràs al teu CAP.</p></div>
  </div>

  <h2 id="diferencies">Les diferències, d'un cop d'ull</h2>
  <div class="table-wrap"><table class="cmp">
    <thead><tr><th scope="col"></th><th scope="col">Psicòleg/òloga sanitari/ària</th><th scope="col">Psiquiatre/a</th></tr></thead>
    <tbody>
      <tr><th scope="row">Formació</th><td>Psicologia i màster sanitari o especialitat PIR</td><td>Medicina i especialitat MIR</td></tr>
      <tr><th scope="row">Què fa</th><td>Avaluació i psicoteràpia</td><td>Diagnòstic, medicació i seguiment; també psicoteràpia</td></tr>
      <tr><th scope="row">Recepta medicaments</th><td>No</td><td>Sí</td></tr>
      <tr><th scope="row">On el trobes</th><td>Centres de salut mental i consulta privada</td><td>Centres de salut mental, hospitals i consulta privada</td></tr>
    </tbody>
  </table></div>

  <h2 id="a-qui-anar">A qui anar</h2>
  <ul>
    <li><strong>Si no saps per on començar,</strong> demana hora al teu CAP. El metge de família et valorarà i, si cal, et derivarà.</li>
    <li><strong>Un psicòleg</strong> és una bona opció si vols entendre què et passa i aprendre a gestionar-ho: ansietat, estat d'ànim baix, estrès, dol, problemes de relació o d'autoestima. Per a l'ansietat i la depressió lleu, les guies clíniques proposen començar per tractaments psicològics.</li>
    <li><strong>Un psiquiatre</strong> és important si els símptomes són greus o no milloren, si hi ha canvis molt intensos de l'estat d'ànim o sents coses que els altres no senten, o si cal valorar una medicació. Normalment s'hi arriba a través del metge de família.</li>
  </ul>
  <div class="notice warn"><strong>Si tens pensaments de fer-te mal, no esperis cap visita</strong>Truca al <a href="tel:024">024</a> (gratuït, 24 h) o al <a href="tel:112">112</a>.</div>

  <h2 id="altres-noms">Psicoterapeuta, coach i altres noms</h2>
  <ul>
    <li>Els professionals sanitaris que fan psicoteràpia són els psicòlegs generals sanitaris, els especialistes en psicologia clínica i els psiquiatres.</li>
    <li>«Psicoterapeuta» o «terapeuta» no és, per si sol, un títol sanitari a Espanya. Si algú es presenta així, pregunta-li quina titulació i quin número de col·legiat té.</li>
    <li>Un coach no és un professional sanitari i no pot tractar problemes de salut mental.</li>
    <li>Un xatbot o una app d'intel·ligència artificial no és un psicòleg. Tampoc l'assistent d'aquest web.</li>
  </ul>
  <p>A <a href="professional.html#confianca">Parlar amb un professional</a> t'expliquem com comprovar la col·legiació.</p>

  <h2 id="junts">Treballar junts</h2>
  <p>Sovint el millor tractament combina la psicoteràpia i la medicació, i el psicòleg, el psiquiatre i el metge de família es coordinen. Si prens medicació, no la deixis ni la canviïs sense parlar-ne amb qui te la recepta.</p>""",
        sources=[
            ("Llei 33/2011, General de Salut Pública: disposició addicional setena (psicòleg general sanitari)", "https://www.boe.es/buscar/act.php?id=BOE-A-2011-15623", "es"),
            ("Llei 44/2003, d'ordenació de les professions sanitàries", "https://www.boe.es/buscar/act.php?id=BOE-A-2003-21340", "es"),
            ("Col·legi Oficial de Psicologia de Catalunya", "https://www.copc.cat", "ca"),
            ("Royal College of Psychiatrists: What to expect of your psychiatrist", "https://www.rcpsych.ac.uk/patients-and-carers/treatments-and-wellbeing/what-to-expect-of-your-psychiatrist-in-the-uk", "en"),
            ("NICE: Depression in adults: treatment and management (NG222)", "https://www.nice.org.uk/guidance/ng222", "en"),
            ("NICE: Generalised anxiety disorder and panic disorder in adults (CG113)", "https://www.nice.org.uk/guidance/cg113", "en"),
        ],
    ),
    dict(
        slug="quan-anar-al-psicoleg",
        icon="🤔",
        h1="Quan cal anar al psicòleg?",
        title="Quan cal anar al psicòleg? Senyals per demanar ajuda",
        desc="Senyals que indiquen que et pot anar bé parlar amb un professional, què fer si dubtes i quan cal ajuda urgent.",
        lead="No cal estar molt malament per demanar ajuda. Demanar-la aviat sol evitar que el problema es faci més gran.",
        toc=[("senyals", "Senyals que et pot anar bé"), ("urgent", "Quan és urgent"), ("sense-trastorn", "També sense un trastorn"),
             ("mites", "Mites que frenen"), ("dubtes", "Si encara dubtes")],
        body="""
  <h2 id="senyals">Senyals que et pot anar bé parlar amb un professional</h2>
  <ul>
    <li>El malestar dura més de dues setmanes i no millora.</li>
    <li>Et costa fer coses del dia a dia: la feina, els estudis, cuidar-te o veure gent.</li>
    <li>Dorms o menges molt més o molt menys que abans.</li>
    <li>Et preocupes tant que no pots pensar en res més, o tens por sense saber per què.</li>
    <li>Ja no gaudeixes de coses que t'agradaven.</li>
    <li>Fas servir l'alcohol, altres drogues, el joc o les pantalles per no pensar-hi.</li>
    <li>Has viscut una situació molt dura (una pèrdua, una separació, una agressió) i no et refàs.</li>
    <li>Les persones properes et diuen que et veuen diferent.</li>
  </ul>
  <p>No cal que es compleixin tots. Si un d'aquests senyals et fa pensar «això em passa a mi», ja és un bon motiu per consultar.</p>

  <h2 id="urgent">Quan és urgent</h2>
  <div class="notice warn"><strong>No esperis una visita</strong>Si penses en el suïcidi o en fer-te mal, si sents que perds el control o si algú corre perill, truca al <a href="tel:024">024</a> (gratuït, 24 h) o al <a href="tel:112">112</a>, o ves a urgències.</div>
  <p>Si tens un atac de pànic o una angoixa molt forta, segueix els passos de <a href="calma.html">Calma't ara</a>.</p>

  <h2 id="sense-trastorn">També sense un trastorn</h2>
  <p>No cal tenir un trastorn per anar al psicòleg. També hi pots anar per:</p>
  <ul>
    <li>prendre una decisió difícil;</li>
    <li>superar una ruptura o un dol;</li>
    <li>millorar l'autoestima o les relacions;</li>
    <li>aprendre a gestionar l'estrès;</li>
    <li>acompanyar un familiar que està malament.</li>
  </ul>

  <h2 id="mites">Mites que frenen</h2>
  <div class="myth"><b>Mite:</b> Anar al psicòleg és per a gent que està molt malament.<br><b style="color:var(--ok)">Realitat:</b> Segons l'OMS, el 2023 gairebé 1 de cada 7 persones al món vivia amb un trastorn mental, sobretot ansietat i depressió. Hi va gent de tota mena, per problemes molt comuns.</div>
  <div class="myth"><b>Mite:</b> Demanar ajuda és de persones febles.<br><b style="color:var(--ok)">Realitat:</b> Reconèixer que necessites ajuda i buscar-la demana valentia. És com anar al metge quan et fa mal alguna cosa.</div>
  <div class="myth"><b>Mite:</b> Només et fan parlar i no serveix de res.<br><b style="color:var(--ok)">Realitat:</b> Les teràpies amb evidència tenen objectius, tècniques concretes i exercicis entre sessions. Les guies clíniques les recomanen com a primer tractament per a molts problemes, com l'ansietat i la depressió.</div>
  <div class="myth"><b>Mite:</b> Si hi vaig, hi hauré d'anar tota la vida.<br><b style="color:var(--ok)">Realitat:</b> Moltes teràpies són breus. La TCC, per exemple, sol durar entre 5 i 15 sessions, segons el problema.</div>

  <h2 id="dubtes">Si encara dubtes</h2>
  <ul>
    <li>Fes un dels <a href="cribratges.html">qüestionaris orientatius</a>. No donen un diagnòstic, però t'ajuden a posar-ho en paraules.</li>
    <li>Llegeix la <a href="trastorns.html">fitxa</a> del que creus que et passa.</li>
    <li>Parla-ho amb el teu metge de família, o amb algú de confiança. A <a href="parlar-ne.html">Com parlar-ne</a> trobaràs frases per començar.</li>
    <li>Prova <a href="pla.html">El meu pla</a>: cinc preguntes i una proposta de petits passos.</li>
  </ul>""",
        sources=[
            ("OMS: Mental disorders (fitxa informativa)", "https://www.who.int/news-room/fact-sheets/detail/mental-disorders", "en"),
            ("NHS: Talking therapies", "https://www.nhs.uk/tests-and-treatments/talking-therapies/", "en"),
            ("NHS: Cognitive behavioural therapy (CBT)", "https://www.nhs.uk/tests-and-treatments/cognitive-behavioural-therapy-cbt/", "en"),
            ("NICE: Depression in adults: treatment and management (NG222)", "https://www.nice.org.uk/guidance/ng222", "en"),
            ("NICE: Generalised anxiety disorder and panic disorder in adults (CG113)", "https://www.nice.org.uk/guidance/cg113", "en"),
        ],
    ),
    dict(
        slug="terapia-en-linia",
        icon="💻",
        h1="Teràpia en línia o presencial?",
        title="Teràpia psicològica en línia o presencial: quina triar",
        desc="Què diu la recerca sobre la teràpia en línia, els avantatges de cada opció, quan és millor anar en persona i com fer-la amb seguretat.",
        lead="Les dues poden funcionar. La millor és la que pots mantenir, amb un professional amb qui et sentis còmode/a.",
        toc=[("recerca", "Què diu la recerca"), ("avantatges", "Avantatges de cada opció"), ("en-persona", "Quan és millor en persona"),
             ("seguretat", "En línia, amb seguretat"), ("apps", "Apps i intel·ligència artificial")],
        body="""
  <h2 id="recerca">Què diu la recerca</h2>
  <p>Una revisió de 20 estudis va trobar que la TCC per internet, amb el suport d'un terapeuta, té efectes semblants als de la TCC presencial en problemes com la depressió, el pànic o l'ansietat social (Carlbring i col., 2018).</p>
  <p>Avui moltes teràpies es fan per videotrucada o per telèfon. Serveis públics com l'NHS britànic les ofereixen en persona, per telèfon, per videotrucada o amb cursos en línia guiats per un terapeuta.</p>

  <h2 id="avantatges">Avantatges de cada opció</h2>
  <div class="grid grid-2">
    <div class="card"><h3>En línia</h3><ul>
      <li>No et desplaces i hi dediques menys temps.</li>
      <li>Tens més horaris i més professionals on triar, també en la teva llengua.</li>
      <li>Pot ser més fàcil començar si et fa vergonya o et costa sortir de casa.</li>
      <li>Pots continuar encara que canviïs de ciutat.</li></ul></div>
    <div class="card"><h3>En persona</h3><ul>
      <li>Hi ha menys distraccions i interrupcions.</li>
      <li>És més fàcil llegir els gestos i el to.</li>
      <li>Tens un espai fora de casa només per a això.</li>
      <li>Algunes intervencions es fan millor cara a cara.</li></ul></div>
  </div>

  <h2 id="en-persona">Quan pot ser millor anar en persona</h2>
  <ul>
    <li>Si estàs en una crisi o tens pensaments de fer-te mal.</li>
    <li>Si els símptomes són greus, per exemple un trastorn alimentari greu o símptomes psicòtics.</li>
    <li>Si a casa no tens un lloc on parlar sense que t'escoltin.</li>
    <li>Si la teràpia és per a un infant petit.</li>
  </ul>
  <p>En tot cas, en parlareu amb el professional: és qui millor et pot orientar.</p>

  <h2 id="seguretat">En línia, amb seguretat</h2>
  <ul>
    <li>Comprova la col·legiació igual que en una consulta presencial: t'expliquem com fer-ho a <a href="professional.html#confianca">Parlar amb un professional</a>.</li>
    <li>Pregunta quina plataforma fa servir i com protegeix la confidencialitat. Millor una eina pensada per a consultes que no pas una xarxa social.</li>
    <li>Busca un lloc tranquil on ningú no t'escolti, i fes servir auriculars.</li>
    <li>Acordeu què fareu si es talla la connexió.</li>
    <li>Digues-li on ets: si hi hagués una emergència, el professional ha de poder demanar ajuda allà on siguis.</li>
  </ul>
  <div class="notice warn"><strong>En una emergència, sigui on sigui el professional</strong>Truca al <a href="tel:112">112</a> o al <a href="tel:024">024</a>.</div>

  <h2 id="apps">Apps i intel·ligència artificial</h2>
  <p>Les apps d'autoajuda i les <a href="eines.html">eines d'aquest web</a> poden ajudar a practicar, però no són una teràpia. Un xatbot d'intel·ligència artificial no és un psicòleg: no et pot avaluar, no coneix la teva història i es pot equivocar. Desconfia de les apps que no diuen qui hi ha al darrere ni què fan amb les teves dades.</p>""",
        sources=[
            ("Carlbring P. i col. (2018). Internet-based vs. face-to-face cognitive behavior therapy for psychiatric and somatic disorders: an updated systematic review and meta-analysis. Cognitive Behaviour Therapy, 47(1), 1-18", "https://doi.org/10.1080/16506073.2017.1401115", "en"),
            ("NHS: Talking therapies", "https://www.nhs.uk/tests-and-treatments/talking-therapies/", "en"),
            ("NHS: Cognitive behavioural therapy (CBT)", "https://www.nhs.uk/tests-and-treatments/cognitive-behavioural-therapy-cbt/", "en"),
            ("Col·legi Oficial de Psicologia de Catalunya", "https://www.copc.cat", "ca"),
        ],
    ),
    dict(
        slug="que-es-la-tcc",
        icon="🔄",
        h1="Què és la teràpia cognitivoconductual (TCC)?",
        title="Què és la teràpia cognitivoconductual (TCC)?",
        desc="Com funciona la TCC, per a quins problemes la recomanen les guies clíniques, com és una sessió i quant dura.",
        lead="És una de les teràpies psicològiques amb més evidència. Treballa sobre el que et passa ara i et dona eines per fer-hi front.",
        toc=[("com-funciona", "Com funciona"), ("per-a-que", "Per a què es recomana"), ("sessio", "Com és una sessió"),
             ("tecniques", "Tècniques habituals"), ("mites", "Mites"), ("altres-terapies", "Altres teràpies amb evidència")],
        body="""
  <h2 id="com-funciona">Com funciona</h2>
  <p>La TCC parteix d'una idea senzilla: el que pensem, el que sentim (les emocions i les sensacions del cos) i el que fem estan connectats i s'influeixen entre ells. Quan estem malament, podem entrar en cercles que mantenen el malestar.</p>
  <div class="card cycle"><strong>Un exemple de cercle</strong><ol>
    <li><b>Pensament:</b> «Si parlo a la reunió, faré el ridícul.»</li>
    <li><b>Emoció i cos:</b> ansietat, el cor batega fort.</li>
    <li><b>Conducta:</b> no dius res i surts tan aviat com pots.</li>
    <li><b>Resultat:</b> l'ansietat baixa una estona, però la por a parlar es fa més gran, i el cercle torna a començar.</li></ol></div>
  <p>A la TCC aprens a detectar aquests cercles i a canviar-los pas a pas, amb el teu terapeuta.</p>

  <h2 id="per-a-que">Per a què es recomana</h2>
  <p>Les guies clíniques del NICE (Regne Unit) recomanen la TCC, o tractaments basats en la TCC, per a molts problemes, entre els quals:</p>
  <ul>
    <li><a href="trastorns/depressio.html">depressió</a>;</li>
    <li><a href="trastorns/ansietat-generalitzada.html">ansietat generalitzada</a> i <a href="trastorns/trastorn-de-panic.html">trastorn de pànic</a>;</li>
    <li><a href="trastorns/ansietat-social.html">ansietat social</a>;</li>
    <li><a href="trastorns/toc.html">trastorn obsessivocompulsiu</a>, amb exposició i prevenció de resposta;</li>
    <li><a href="trastorns/estres-posttraumatic.html">estrès posttraumàtic</a>, amb TCC centrada en el trauma;</li>
    <li><a href="trastorns/trastorns-alimentaris.html">trastorns de la conducta alimentària</a>.</li>
  </ul>
  <p>També pot ajudar en altres problemes, com l'<a href="trastorns/insomni.html">insomni</a>.</p>

  <h2 id="sessio">Com és una sessió</h2>
  <ul>
    <li>Sol haver-hi una sessió cada setmana o cada dues setmanes.</li>
    <li>Normalment, en calen entre 5 i 15, segons el problema.</li>
    <li>Al principi acordeu objectius concrets: què voldries que canviés.</li>
    <li>A cada sessió reviseu com ha anat, treballeu un tema i acordeu què practicaràs.</li>
    <li>Practicar entre sessions és important perquè la TCC funcioni.</li>
    <li>Es pot fer en persona, en línia, per telèfon, en grup o amb un programa d'autoajuda guiat per un terapeuta.</li>
  </ul>

  <h2 id="tecniques">Tècniques habituals</h2>
  <ul>
    <li><strong>Reestructuració cognitiva:</strong> mirar els pensaments i buscar-ne alternatives més ajustades. Ho pots practicar amb el <a href="eines.html#pensaments">diari de pensaments</a>.</li>
    <li><strong>Activació conductual:</strong> tornar a fer, a poc a poc, activitats que donen plaer o sensació d'assoliment. Prova l'<a href="eines-tcc.html#activacio">eina d'activació conductual</a>.</li>
    <li><strong>Exposició gradual:</strong> apropar-se pas a pas al que fa por, sense fugir-ne. En tens un exemple a les <a href="ansietat-social-eines.html">eines per a l'ansietat social</a>.</li>
    <li><strong>Experiments conductuals:</strong> posar a prova una predicció («si dic que no, s'enfadarà») i veure què passa de veritat.</li>
    <li><strong>Respiració i relaxació:</strong> per baixar l'activació del cos. Tens <a href="eines.html#respiracio">respiració guiada</a> i <a href="eines.html#relaxacio">relaxació muscular</a>.</li>
    <li><strong>Resolució de problemes</strong> i <strong>temps de preocupació</strong>: tens les eines de <a href="eines-tcc.html#problemes">resolució de problemes</a> i de <a href="eines-tcc.html#preocupacio">temps de preocupació</a>.</li>
    <li><strong>Hàbits de son</strong>, amb el <a href="eines-tcc.html#son">diari de son</a>.</li>
  </ul>
  <div class="notice soft"><strong>Les eines no substitueixen la teràpia</strong>T'ajuden a practicar, però un professional adapta el tractament al que et passa a tu.</div>

  <h2 id="mites">Mites</h2>
  <div class="myth"><b>Mite:</b> La TCC és pensar en positiu.<br><b style="color:var(--ok)">Realitat:</b> Es tracta de pensar de manera més realista, no de convèncer-te que tot va bé.</div>
  <div class="myth"><b>Mite:</b> La TCC no té en compte el passat.<br><b style="color:var(--ok)">Realitat:</b> Se centra en el present, però també mira com s'han format els patrons que et fan mal.</div>
  <div class="myth"><b>Mite:</b> És una teràpia freda, de fitxes.<br><b style="color:var(--ok)">Realitat:</b> La relació amb el terapeuta també és important a la TCC. Els registres només són una eina.</div>

  <h2 id="altres-terapies">Altres teràpies amb evidència</h2>
  <p>La TCC no és l'única teràpia que funciona. Segons el problema, les guies també recomanen altres opcions, com la teràpia interpersonal per a la depressió, l'EMDR per a l'estrès posttraumàtic, la teràpia dialèctica conductual en el trastorn límit de la personalitat o la teràpia familiar en els trastorns alimentaris de joves. El professional t'ha d'explicar per què et proposa un tractament.</p>
  <p>Algunes teràpies combinen la TCC amb el mindfulness, com la teràpia cognitiva basada en mindfulness (MBCT), que les guies del NICE proposen per prevenir recaigudes de la depressió. En pots provar algunes pràctiques a <a href="mindfulness.html">Mindfulness i autocompassió</a>. També hi ha professionals que fan servir la <a href="hipnosi.html">hipnosi clínica</a> com a complement.</p>""",
        sources=[
            ("NHS: Cognitive behavioural therapy (CBT)", "https://www.nhs.uk/tests-and-treatments/cognitive-behavioural-therapy-cbt/", "en"),
            ("NIMH: Psychotherapies", "https://www.nimh.nih.gov/health/topics/psychotherapies", "en"),
            ("NICE: Depression in adults: treatment and management (NG222)", "https://www.nice.org.uk/guidance/ng222", "en"),
            ("NICE: Generalised anxiety disorder and panic disorder in adults (CG113)", "https://www.nice.org.uk/guidance/cg113", "en"),
            ("NICE: Social anxiety disorder: recognition, assessment and treatment (CG159)", "https://www.nice.org.uk/guidance/cg159", "en"),
            ("NICE: Obsessive-compulsive disorder and body dysmorphic disorder: treatment (CG31)", "https://www.nice.org.uk/guidance/cg31", "en"),
            ("NICE: Post-traumatic stress disorder (NG116)", "https://www.nice.org.uk/guidance/ng116", "en"),
            ("NICE: Eating disorders: recognition and treatment (NG69)", "https://www.nice.org.uk/guidance/ng69", "en"),
            ("NICE: Borderline personality disorder: recognition and management (CG78)", "https://www.nice.org.uk/guidance/cg78", "en"),
        ],
    ),
    dict(
        slug="hipnosi",
        icon="🌀",
        h1="La hipnosi clínica: què és i quan pot ajudar",
        title="Hipnosi clínica: què és, per a què serveix i riscos",
        desc="Què és la hipnosi clínica, per a què hi ha proves que ajuda, quins mites cal descartar, quins riscos té i com triar un professional.",
        lead="Alguns professionals sanitaris la fan servir com a complement d'altres tractaments. No té res a veure amb els espectacles de la televisió.",
        toc=[("que-es", "Què és"), ("mites", "Mites"), ("evidencia", "Per a què hi ha més proves"),
             ("no-serveix", "Per a què no hi ha prou proves"), ("riscos", "Riscos i quan no és recomanable"), ("triar", "Com triar un professional")],
        body="""
  <h2 id="que-es">Què és</h2>
  <p>La Societat de Psicologia de la Hipnosi (divisió 30 de l'Associació Americana de Psicologia) la defineix com un estat de consciència amb l'atenció molt concentrada i menys atenció al que passa al voltant, en què la persona respon més fàcilment a les suggestions.</p>
  <p>A la consulta, el professional sol començar amb unes instruccions per relaxar-te i concentrar-te. Després et fa suggestions relacionades amb l'objectiu: per exemple, notar menys el dolor o sentir més calma davant d'una prova mèdica. Sovint t'ensenya a fer autohipnosi perquè ho puguis practicar a casa.</p>
  <p>No és dormir. Estàs despert/a, t'adones del que t'envolta i no perds el control.</p>
  <div class="notice soft"><strong>És una tècnica, no una teràpia sencera</strong>La hipnosi clínica es fa servir dins d'un tractament, juntament amb altres tècniques. Per exemple, es pot combinar amb la <a href="que-es-la-tcc.html">TCC</a>.</div>

  <h2 id="mites">Mites</h2>
  <div class="myth"><b>Mite:</b> La persona que hipnotitza et controla i et pot fer fer qualsevol cosa.<br><b style="color:var(--ok)">Realitat:</b> No perds el control. La hipnosi clínica, precisament, busca que aprenguis a regular-te tu.</div>
  <div class="myth"><b>Mite:</b> La hipnosi és el que surt a la televisió.<br><b style="color:var(--ok)">Realitat:</b> Els espectacles la fan servir com a teatre. La Divisió de Psicoteràpia del Consell General de la Psicologia d'Espanya ha criticat aquests programes perquè en donen una imatge falsa. A més, fer servir com a espectacle una tècnica sanitària pot afavorir l'intrusisme.</div>
  <div class="myth"><b>Mite:</b> Amb hipnosi pots recuperar amb exactitud records oblidats.<br><b style="color:var(--ok)">Realitat:</b> La hipnosi pot crear records falsos. Per això no s'ha de fer servir per «descobrir» traumes o fets del passat.</div>

  <h2 id="evidencia">Per a què hi ha més proves</h2>
  <p>Una revisió de 2024 va reunir 49 metanàlisis publicades en els últims 20 anys. Les proves més sòlides eren per a:</p>
  <ul>
    <li><strong>Procediments mèdics:</strong> per reduir el dolor i el malestar durant intervencions, proves o cirurgies.</li>
    <li><strong>El dolor:</strong> com a part del tractament.</li>
  </ul>
  <p>També hi ha resultats en infants i adolescents. Però només 9 de les 49 metanàlisis eren de bona qualitat, i encara cal comparar millor la hipnosi amb els tractaments que ja funcionen.</p>
  <p>En la <strong>síndrome del còlon irritable</strong>, les guies del NICE (Regne Unit) proposen valorar una teràpia psicològica (TCC, hipnoteràpia o una altra) quan els símptomes continuen després de 12 mesos de tractament amb medicaments.</p>

  <h2 id="no-serveix">Per a què no hi ha prou proves</h2>
  <ul>
    <li><strong>Deixar de fumar:</strong> una revisió Cochrane de 2019 no va trobar proves fiables que la hipnoteràpia ajudi més que altres tipus de suport. Si vols deixar de fumar, parla amb el teu CAP: hi ha tractaments que sí que funcionen.</li>
    <li><strong>Recuperar records:</strong> pel risc de records falsos.</li>
    <li><strong>Com a tractament únic</strong> de problemes com la depressió greu o la psicosi.</li>
  </ul>
  <p>Desconfia de qui promet resultats ràpids o garantits, en una sola sessió o per a qualsevol problema.</p>

  <h2 id="riscos">Riscos i quan no és recomanable</h2>
  <p>Amb un professional qualificat i amb experiència, la hipnosi es considera segura. De vegades pot provocar mareig, mal de cap, ansietat, mal de panxa o records falsos.</p>
  <p>No és recomanable si tens:</p>
  <ul>
    <li>una depressió greu;</li>
    <li>psicosi;</li>
    <li>un problema amb l'alcohol o altres drogues;</li>
    <li>un dolor crònic que encara no ha valorat un metge.</li>
  </ul>

  <h2 id="triar">Com triar un professional</h2>
  <ul>
    <li><strong>Que sigui un professional sanitari:</strong> un psicòleg o psicòloga sanitari/ària o un metge o metgessa col·legiat/da, amb formació en hipnosi. Pots comprovar la col·legiació, com t'expliquem a <a href="professional.html#confianca">com triar un psicòleg</a>.</li>
    <li><strong>Que t'expliqui per què</strong> te la proposa, què en pots esperar i amb quines altres tècniques la combinarà.</li>
    <li><strong>Desconfia</strong> de la «regressió» per trobar records oblidats o vides passades, de les promeses de curació i de qui no és professional sanitari.</li>
  </ul>""",
        sources=[
            ("Elkins G. R. et al. (2015). Advancing Research and Practice: The Revised APA Division 30 Definition of Hypnosis. International Journal of Clinical and Experimental Hypnosis, 63(1), 1-9", "https://doi.org/10.1080/00207144.2014.961870", "en"),
            ("Rosendahl J., Alldredge C. T., Haddenhorst A. (2024). Meta-analytic evidence on the efficacy of hypnosis for mental and somatic health issues: a 20-year perspective. Frontiers in Psychology, 14", "https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1330238/full", "en"),
            ("NICE: Irritable bowel syndrome in adults: diagnosis and management (CG61)", "https://www.nice.org.uk/guidance/cg61/chapter/Recommendations", "en"),
            ("Barnes J. et al. (2019). Hypnotherapy for smoking cessation. Cochrane Database of Systematic Reviews", "https://doi.org/10.1002/14651858.CD001008.pub3", "en"),
            ("Better Health Channel (Govern de Victòria, Austràlia): Hypnosis", "https://www.betterhealth.vic.gov.au/health/ConditionsAndTreatments/hypnosis", "en"),
            ("Infocop (Consejo General de la Psicología): El uso de la hipnosis en los espectáculos de televisión", "https://www.infocop.es/el-uso-de-la-hipnosis-en-los-espectaculos-de-television/", "es"),
        ],
    ),
]

# Pla de seguretat: fonts (la pàgina es genera a build.py)
SAFETY_SOURCES = [
    ("Stanley B., Brown G. K. (2012). Safety Planning Intervention: A Brief Intervention to Mitigate Suicide Risk. Cognitive and Behavioral Practice, 19(2), 256-264", "https://doi.org/10.1016/j.cbpra.2011.01.001", "en"),
    ("NICE: Self-harm: assessment, management and preventing recurrence (NG225)", "https://www.nice.org.uk/guidance/ng225", "en"),
    ("Ministeri de Sanitat: Línia 024 d'atenció a la conducta suïcida", "https://www.sanidad.gob.es/linea024/home.htm", "es"),
]
