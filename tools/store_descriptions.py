# Descripciones largas de la ficha de la Chrome Web Store, una por idioma.
# Misma estructura y mismas funciones en todos para evitar «Misleading metadata».
#   python3 tools/store_descriptions.py   -> store/descripciones.html y store/descripciones/<idioma>.txt
import os, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'screens'))
from pages import C as SHOTS, SHOTS_URL

SITES = '• ChatGPT\n• Claude\n• Gemini\n• Microsoft Copilot\n• Perplexity\n• DeepSeek\n• Grok\n• Le Chat (Mistral)'
REPO = 'https://github.com/GofioDesign/IA-PDF.MD.IA'
LANGS_LINE = {
 'es': 'Español, inglés, francés, alemán, italiano, portugués (Brasil y Portugal), neerlandés, polaco, turco, ruso, japonés, coreano y chino (simplificado y tradicional).',
}

D = {}
SEP = lambda k: '' if k in ('ja', 'zh_CN', 'zh_TW') else ' '  # sin espacio tras 。 en chino y japonés

D['es'] = f'''Guarda en PDF o imprime tus conversaciones con cualquier IA en una vista limpia y fácil de leer: sin menús, botones ni barras laterales.

Antes funcionaba solo con ChatGPT; desde la versión 2.0 funciona con las principales IAs y con cualquier página web.

FUNCIONA CON
{SITES}
• Cualquier otra web: imprime el contenido principal de la página.
• Texto seleccionado: si seleccionas una parte, imprime solo esa parte.

QUÉ OBTIENES
• Tus preguntas y las respuestas, en orden y bien separadas.
• Código con resaltado de sintaxis y el nombre del lenguaje, venga de webs que usan Prism, Highlight.js u otro sistema.
• Tablas, listas, enlaces, imágenes y fórmulas matemáticas.
• Conversaciones completas, también las largas que la web carga a trozos.
• Un PDF siempre claro y legible, aunque uses el tema oscuro.

AJUSTES ANTES DE IMPRIMIR
• Edita el título del documento.
• Oculta tus mensajes y deja solo las respuestas.
• Muestra u oculta quién habla en cada mensaje.
• Modo compacto y tres tamaños de letra.
• Tema oscuro para leer en pantalla.
• Crédito discreto al pie del PDF, que puedes quitar con una casilla.

EN TU IDIOMA
Español, inglés, francés, alemán, italiano, portugués (Brasil y Portugal), neerlandés, polaco, turco, ruso, japonés, coreano y chino (simplificado y tradicional).

CÓMO SE USA
1. Fija la extensión en la barra: icono de la pieza de puzle → chincheta. Al instalarla verás una pantalla que te lo explica.
2. Abre la conversación en la web de la IA.
3. Pulsa el icono de la extensión (o Alt+Shift+P).
4. Revisa la vista limpia, pulsa «Imprimir / Guardar PDF» y elige «Guardar como PDF».

CASOS DE USO
• Guardar preguntas y respuestas para estudiar.
• Imprimir ejemplos de código para clases o talleres.
• Exportar una conversación para documentación técnica.
• Compartir un PDF limpio con clientes o compañeros.

PRIVACIDAD
La extensión solo lee la pestaña cuando tú pulsas el icono. Todo se procesa en tu navegador: no envía tus conversaciones a ningún servidor, no usa analítica ni servicios de terceros. Solo guarda en tu navegador tus preferencias y un contador de usos para invitarte, de vez en cuando, a valorarla o a donar (siempre voluntario).

CÓDIGO ABIERTO
{REPO}
Si alguna IA deja de verse bien (cambian su web a menudo), avísanos en la página de issues y lo arreglamos.

Desarrollado por Gofio Design. Proyecto independiente, sin relación con los servicios mencionados.'''

D['en'] = f'''Save as PDF or print your conversations with any AI in a clean, readable view — no menus, buttons or sidebars.

It used to work only with ChatGPT; since version 2.0 it works with the main AI assistants and with any web page.

WORKS WITH
{SITES}
• Any other website: prints the main content of the page.
• Selected text: select a part and only that part is printed.

WHAT YOU GET
• Your prompts and the answers, in order and clearly separated.
• Syntax-highlighted code with the language name, whether the site uses Prism, Highlight.js or something else.
• Tables, lists, links, images and math formulas.
• Full conversations, including long ones the site loads in chunks.
• A PDF that is always clean and readable, even if you use dark mode.

SETTINGS BEFORE PRINTING
• Edit the document title.
• Hide your prompts and keep only the answers.
• Show or hide who is speaking in each message.
• Compact mode and three font sizes.
• Dark theme for reading on screen.
• A small footer credit in the PDF, which you can remove with one checkbox.

IN YOUR LANGUAGE
Spanish, English, French, German, Italian, Portuguese (Brazil and Portugal), Dutch, Polish, Turkish, Russian, Japanese, Korean and Chinese (Simplified and Traditional).

HOW TO USE
1. Pin the extension to the toolbar: puzzle-piece icon → pin. A welcome screen explains it after installing.
2. Open the conversation on the AI's website.
3. Click the extension icon (or Alt+Shift+P).
4. Check the clean view, click "Print / Save PDF" and choose "Save as PDF".

USE CASES
• Keep questions and answers for study.
• Print code examples for classes or workshops.
• Export a conversation for technical documentation.
• Share a clean PDF with clients or teammates.

PRIVACY
The extension only reads the tab when you click the icon. Everything is processed in your browser: your conversations are never sent to any server, and there are no analytics or third-party services. It only stores your preferences and a usage counter in your browser, to occasionally invite you to rate it or donate (always optional).

OPEN SOURCE
{REPO}
If an AI site stops looking right (they change often), let us know on the issues page and we'll fix it.

Made by Gofio Design. Independent project, not affiliated with any of the services mentioned.'''

D['fr'] = f'''Enregistrez en PDF ou imprimez vos conversations avec n’importe quelle IA dans une vue épurée et facile à lire : sans menus, boutons ni barres latérales.

Auparavant elle ne fonctionnait qu’avec ChatGPT ; depuis la version 2.0, elle fonctionne avec les principales IA et avec n’importe quelle page web.

FONCTIONNE AVEC
{SITES}
• Tout autre site : imprime le contenu principal de la page.
• Texte sélectionné : si vous sélectionnez un passage, seul ce passage est imprimé.

CE QUE VOUS OBTENEZ
• Vos questions et les réponses, dans l’ordre et bien séparées.
• Le code avec coloration syntaxique et le nom du langage, que le site utilise Prism, Highlight.js ou autre chose.
• Tableaux, listes, liens, images et formules mathématiques.
• Les conversations complètes, même les longues que le site charge par morceaux.
• Un PDF toujours clair et lisible, même si vous utilisez le thème sombre.

RÉGLAGES AVANT D’IMPRIMER
• Modifiez le titre du document.
• Masquez vos messages pour ne garder que les réponses.
• Affichez ou masquez qui parle dans chaque message.
• Mode compact et trois tailles de texte.
• Thème sombre pour lire à l’écran.
• Une mention discrète en pied de page du PDF, que vous pouvez retirer d’un clic.

DANS VOTRE LANGUE
Espagnol, anglais, français, allemand, italien, portugais (Brésil et Portugal), néerlandais, polonais, turc, russe, japonais, coréen et chinois (simplifié et traditionnel).

MODE D’EMPLOI
1. Épinglez l’extension dans la barre : icône de la pièce de puzzle → épingle. Un écran de bienvenue l’explique après l’installation.
2. Ouvrez la conversation sur le site de l’IA.
3. Cliquez sur l’icône de l’extension (ou Alt+Maj+P).
4. Vérifiez la vue épurée, cliquez sur « Imprimer / Enregistrer en PDF » et choisissez « Enregistrer au format PDF ».

CAS D’USAGE
• Garder questions et réponses pour étudier.
• Imprimer des exemples de code pour des cours ou des ateliers.
• Exporter une conversation pour de la documentation technique.
• Partager un PDF épuré avec des clients ou des collègues.

CONFIDENTIALITÉ
L’extension ne lit l’onglet que lorsque vous cliquez sur l’icône. Tout est traité dans votre navigateur : vos conversations ne sont envoyées à aucun serveur, sans statistiques ni services tiers. Elle enregistre seulement dans votre navigateur vos préférences et un compteur d’utilisation, pour vous inviter de temps en temps à la noter ou à faire un don (toujours facultatif).

CODE OUVERT
{REPO}
Si une IA ne s’affiche plus correctement (leurs sites changent souvent), signalez-le sur la page des issues et nous corrigerons.

Développée par Gofio Design. Projet indépendant, sans lien avec les services mentionnés.'''

D['de'] = f'''Speichern oder drucken Sie Ihre Gespräche mit jeder KI als PDF – in einer sauberen, gut lesbaren Ansicht ohne Menüs, Schaltflächen und Seitenleisten.

Früher funktionierte sie nur mit ChatGPT; seit Version 2.0 funktioniert sie mit den wichtigsten KIs und mit jeder Webseite.

FUNKTIONIERT MIT
{SITES}
• Jeder anderen Website: druckt den Hauptinhalt der Seite.
• Markiertem Text: Markieren Sie einen Teil, wird nur dieser gedruckt.

DAS BEKOMMEN SIE
• Ihre Fragen und die Antworten, in Reihenfolge und klar getrennt.
• Code mit Syntaxhervorhebung und Name der Sprache, egal ob die Website Prism, Highlight.js oder etwas anderes nutzt.
• Tabellen, Listen, Links, Bilder und mathematische Formeln.
• Vollständige Gespräche, auch lange, die die Website stückweise lädt.
• Ein immer klares, gut lesbares PDF, auch wenn Sie das dunkle Design nutzen.

EINSTELLUNGEN VOR DEM DRUCKEN
• Titel des Dokuments bearbeiten.
• Eigene Nachrichten ausblenden und nur die Antworten behalten.
• Anzeigen oder ausblenden, wer in jeder Nachricht spricht.
• Kompaktmodus und drei Schriftgrößen.
• Dunkles Design zum Lesen am Bildschirm.
• Ein dezenter Hinweis in der Fußzeile des PDFs, abschaltbar per Kästchen.

IN IHRER SPRACHE
Spanisch, Englisch, Französisch, Deutsch, Italienisch, Portugiesisch (Brasilien und Portugal), Niederländisch, Polnisch, Türkisch, Russisch, Japanisch, Koreanisch und Chinesisch (vereinfacht und traditionell).

SO GEHT ES
1. Erweiterung an die Leiste anheften: Puzzleteil-Symbol → Stecknadel. Nach der Installation erklärt es ein Willkommensbildschirm.
2. Öffnen Sie das Gespräch auf der Website der KI.
3. Klicken Sie auf das Symbol der Erweiterung (oder Alt+Umschalt+P).
4. Prüfen Sie die saubere Ansicht, klicken Sie auf „Drucken / Als PDF speichern“ und wählen Sie „Als PDF speichern“.

ANWENDUNGSFÄLLE
• Fragen und Antworten zum Lernen aufbewahren.
• Codebeispiele für Unterricht oder Workshops drucken.
• Ein Gespräch für technische Dokumentation exportieren.
• Ein sauberes PDF mit Kunden oder im Team teilen.

DATENSCHUTZ
Die Erweiterung liest den Tab nur, wenn Sie auf das Symbol klicken. Alles wird in Ihrem Browser verarbeitet: Ihre Gespräche werden an keinen Server gesendet, ohne Analysen oder Drittanbieterdienste. Sie speichert nur in Ihrem Browser Ihre Einstellungen und einen Nutzungszähler, um Sie gelegentlich um eine Bewertung oder eine Spende zu bitten (immer freiwillig).

OPEN SOURCE
{REPO}
Wenn eine KI nicht mehr richtig dargestellt wird (ihre Websites ändern sich oft), melden Sie es auf der Issues-Seite und wir beheben es.

Entwickelt von Gofio Design. Unabhängiges Projekt, ohne Verbindung zu den genannten Diensten.'''

D['it'] = f'''Salva in PDF o stampa le tue conversazioni con qualsiasi IA in una vista pulita e facile da leggere: senza menu, pulsanti né barre laterali.

Prima funzionava solo con ChatGPT; dalla versione 2.0 funziona con le principali IA e con qualsiasi pagina web.

FUNZIONA CON
{SITES}
• Qualsiasi altro sito: stampa il contenuto principale della pagina.
• Testo selezionato: se selezioni una parte, viene stampata solo quella.

COSA OTTIENI
• Le tue domande e le risposte, in ordine e ben separate.
• Codice con evidenziazione della sintassi e il nome del linguaggio, che il sito usi Prism, Highlight.js o altro.
• Tabelle, elenchi, link, immagini e formule matematiche.
• Conversazioni complete, anche quelle lunghe che il sito carica a pezzi.
• Un PDF sempre chiaro e leggibile, anche se usi il tema scuro.

IMPOSTAZIONI PRIMA DI STAMPARE
• Modifica il titolo del documento.
• Nascondi i tuoi messaggi e lascia solo le risposte.
• Mostra o nascondi chi parla in ogni messaggio.
• Modalità compatta e tre dimensioni del testo.
• Tema scuro per leggere a schermo.
• Un credito discreto a piè di pagina del PDF, che puoi togliere con una casella.

NELLA TUA LINGUA
Spagnolo, inglese, francese, tedesco, italiano, portoghese (Brasile e Portogallo), olandese, polacco, turco, russo, giapponese, coreano e cinese (semplificato e tradizionale).

COME SI USA
1. Fissa l’estensione nella barra: icona del pezzo di puzzle → puntina. Dopo l’installazione lo spiega una schermata di benvenuto.
2. Apri la conversazione sul sito dell’IA.
3. Fai clic sull’icona dell’estensione (o Alt+Maiusc+P).
4. Controlla la vista pulita, fai clic su «Stampa / Salva PDF» e scegli «Salva come PDF».

CASI D’USO
• Conservare domande e risposte per studiare.
• Stampare esempi di codice per lezioni o workshop.
• Esportare una conversazione per documentazione tecnica.
• Condividere un PDF pulito con clienti o colleghi.

PRIVACY
L’estensione legge la scheda solo quando fai clic sull’icona. Tutto viene elaborato nel tuo browser: le conversazioni non vengono inviate a nessun server, senza statistiche né servizi di terzi. Salva nel tuo browser solo le tue preferenze e un contatore di utilizzi, per invitarti ogni tanto a valutarla o a fare una donazione (sempre facoltativo).

CODICE APERTO
{REPO}
Se un’IA non si vede più bene (i loro siti cambiano spesso), segnalacelo nella pagina delle issue e lo sistemiamo.

Sviluppata da Gofio Design. Progetto indipendente, senza legami con i servizi citati.'''

D['pt_BR'] = f'''Salve em PDF ou imprima suas conversas com qualquer IA em uma visão limpa e fácil de ler: sem menus, botões nem barras laterais.

Antes funcionava só com o ChatGPT; desde a versão 2.0 funciona com as principais IAs e com qualquer página da web.

FUNCIONA COM
{SITES}
• Qualquer outro site: imprime o conteúdo principal da página.
• Texto selecionado: se você selecionar um trecho, só ele é impresso.

O QUE VOCÊ RECEBE
• Suas perguntas e as respostas, em ordem e bem separadas.
• Código com destaque de sintaxe e o nome da linguagem, seja o site com Prism, Highlight.js ou outro sistema.
• Tabelas, listas, links, imagens e fórmulas matemáticas.
• Conversas completas, inclusive as longas que o site carrega em partes.
• Um PDF sempre claro e legível, mesmo se você usa o tema escuro.

AJUSTES ANTES DE IMPRIMIR
• Edite o título do documento.
• Oculte suas mensagens e deixe só as respostas.
• Mostre ou oculte quem fala em cada mensagem.
• Modo compacto e três tamanhos de letra.
• Tema escuro para ler na tela.
• Um crédito discreto no rodapé do PDF, que você pode remover com uma caixa.

NO SEU IDIOMA
Espanhol, inglês, francês, alemão, italiano, português (Brasil e Portugal), holandês, polonês, turco, russo, japonês, coreano e chinês (simplificado e tradicional).

COMO USAR
1. Fixe a extensão na barra: ícone de peça de quebra-cabeça → alfinete. Uma tela de boas-vindas explica isso após a instalação.
2. Abra a conversa no site da IA.
3. Clique no ícone da extensão (ou Alt+Shift+P).
4. Confira a visão limpa, clique em “Imprimir / Salvar PDF” e escolha “Salvar como PDF”.

CASOS DE USO
• Guardar perguntas e respostas para estudar.
• Imprimir exemplos de código para aulas ou workshops.
• Exportar uma conversa para documentação técnica.
• Compartilhar um PDF limpo com clientes ou colegas.

PRIVACIDADE
A extensão só lê a aba quando você clica no ícone. Tudo é processado no seu navegador: suas conversas não são enviadas a nenhum servidor, sem análises nem serviços de terceiros. Ela só guarda no seu navegador suas preferências e um contador de usos, para convidar você de vez em quando a avaliá-la ou a doar (sempre opcional).

CÓDIGO ABERTO
{REPO}
Se alguma IA deixar de aparecer bem (os sites mudam com frequência), avise na página de issues e nós corrigimos.

Desenvolvido por Gofio Design. Projeto independente, sem relação com os serviços mencionados.'''

D['pt_PT'] = f'''Guarde em PDF ou imprima as suas conversas com qualquer IA numa vista limpa e fácil de ler: sem menus, botões nem barras laterais.

Antes funcionava só com o ChatGPT; desde a versão 2.0 funciona com as principais IA e com qualquer página web.

FUNCIONA COM
{SITES}
• Qualquer outro site: imprime o conteúdo principal da página.
• Texto selecionado: se selecionar um excerto, só esse excerto é impresso.

O QUE OBTÉM
• As suas perguntas e as respostas, por ordem e bem separadas.
• Código com realce de sintaxe e o nome da linguagem, quer o site use Prism, Highlight.js ou outro sistema.
• Tabelas, listas, ligações, imagens e fórmulas matemáticas.
• Conversas completas, incluindo as longas que o site carrega por partes.
• Um PDF sempre claro e legível, mesmo que use o tema escuro.

AJUSTES ANTES DE IMPRIMIR
• Edite o título do documento.
• Oculte as suas mensagens e deixe só as respostas.
• Mostre ou oculte quem fala em cada mensagem.
• Modo compacto e três tamanhos de letra.
• Tema escuro para ler no ecrã.
• Um crédito discreto no rodapé do PDF, que pode remover com uma caixa.

NO SEU IDIOMA
Espanhol, inglês, francês, alemão, italiano, português (Brasil e Portugal), neerlandês, polaco, turco, russo, japonês, coreano e chinês (simplificado e tradicional).

COMO USAR
1. Afixe a extensão na barra: ícone da peça de puzzle → pionés. Um ecrã de boas-vindas explica-o após a instalação.
2. Abra a conversa no site da IA.
3. Clique no ícone da extensão (ou Alt+Shift+P).
4. Reveja a vista limpa, clique em «Imprimir / Guardar PDF» e escolha «Guardar como PDF».

CASOS DE UTILIZAÇÃO
• Guardar perguntas e respostas para estudar.
• Imprimir exemplos de código para aulas ou workshops.
• Exportar uma conversa para documentação técnica.
• Partilhar um PDF limpo com clientes ou colegas.

PRIVACIDADE
A extensão só lê o separador quando clica no ícone. Tudo é processado no seu navegador: as suas conversas não são enviadas para nenhum servidor, sem estatísticas nem serviços de terceiros. Só guarda no seu navegador as suas preferências e um contador de utilizações, para o convidar de vez em quando a avaliá-la ou a fazer um donativo (sempre opcional).

CÓDIGO ABERTO
{REPO}
Se alguma IA deixar de aparecer bem (os sites mudam com frequência), avise na página de issues e corrigimos.

Desenvolvido por Gofio Design. Projeto independente, sem relação com os serviços mencionados.'''

D['nl'] = f'''Sla je gesprekken met elke AI op als pdf of druk ze af, in een strak en goed leesbaar overzicht: zonder menu’s, knoppen of zijbalken.

Eerst werkte ze alleen met ChatGPT; sinds versie 2.0 werkt ze met de belangrijkste AI’s en met elke webpagina.

WERKT MET
{SITES}
• Elke andere website: drukt de hoofdinhoud van de pagina af.
• Geselecteerde tekst: selecteer een deel en alleen dat wordt afgedrukt.

WAT JE KRIJGT
• Je vragen en de antwoorden, op volgorde en duidelijk gescheiden.
• Code met syntaxismarkering en de naam van de taal, of de site nu Prism, Highlight.js of iets anders gebruikt.
• Tabellen, lijsten, links, afbeeldingen en wiskundige formules.
• Volledige gesprekken, ook lange die de site in stukken laadt.
• Een pdf die altijd helder en leesbaar is, ook als je het donkere thema gebruikt.

INSTELLINGEN VOOR HET AFDRUKKEN
• Bewerk de titel van het document.
• Verberg je eigen berichten en houd alleen de antwoorden over.
• Toon of verberg wie er in elk bericht spreekt.
• Compacte modus en drie lettergroottes.
• Donker thema om op het scherm te lezen.
• Een kleine vermelding in de voettekst van de pdf, uit te zetten met één vinkje.

IN JOUW TAAL
Spaans, Engels, Frans, Duits, Italiaans, Portugees (Brazilië en Portugal), Nederlands, Pools, Turks, Russisch, Japans, Koreaans en Chinees (vereenvoudigd en traditioneel).

ZO GEBRUIK JE HET
1. Zet de extensie vast in de balk: puzzelstukje → punaise. Na de installatie legt een welkomstscherm het uit.
2. Open het gesprek op de website van de AI.
3. Klik op het pictogram van de extensie (of Alt+Shift+P).
4. Bekijk het overzicht, klik op ‘Afdrukken / Pdf opslaan’ en kies ‘Opslaan als pdf’.

TOEPASSINGEN
• Vragen en antwoorden bewaren om te studeren.
• Codevoorbeelden afdrukken voor lessen of workshops.
• Een gesprek exporteren voor technische documentatie.
• Een strakke pdf delen met klanten of collega’s.

PRIVACY
De extensie leest het tabblad alleen als je op het pictogram klikt. Alles wordt in je browser verwerkt: je gesprekken worden naar geen enkele server gestuurd, zonder statistieken of diensten van derden. Ze bewaart in je browser alleen je voorkeuren en een gebruiksteller, om je af en toe te vragen haar te beoordelen of te doneren (altijd vrijwillig).

OPEN SOURCE
{REPO}
Ziet een AI-site er niet meer goed uit (ze veranderen vaak)? Meld het op de issues-pagina en we lossen het op.

Gemaakt door Gofio Design. Onafhankelijk project, niet verbonden aan de genoemde diensten.'''

D['pl'] = f'''Zapisuj do PDF lub drukuj rozmowy z dowolną AI w przejrzystym, czytelnym widoku: bez menu, przycisków i pasków bocznych.

Wcześniej działało tylko z ChatGPT; od wersji 2.0 działa z najważniejszymi AI i z każdą stroną internetową.

DZIAŁA Z
{SITES}
• Każdą inną stroną: drukuje główną treść strony.
• Zaznaczonym tekstem: jeśli zaznaczysz fragment, wydrukowany zostanie tylko on.

CO OTRZYMUJESZ
• Twoje pytania i odpowiedzi, po kolei i wyraźnie oddzielone.
• Kod z podświetlaniem składni i nazwą języka, niezależnie od tego, czy strona używa Prism, Highlight.js czy czegoś innego.
• Tabele, listy, linki, obrazy i wzory matematyczne.
• Pełne rozmowy, także długie, które strona wczytuje partiami.
• Zawsze jasny i czytelny PDF, nawet jeśli używasz ciemnego motywu.

USTAWIENIA PRZED DRUKOWANIEM
• Edytuj tytuł dokumentu.
• Ukryj swoje wiadomości i zostaw tylko odpowiedzi.
• Pokaż lub ukryj, kto mówi w każdej wiadomości.
• Tryb kompaktowy i trzy rozmiary czcionki.
• Ciemny motyw do czytania na ekranie.
• Dyskretna informacja w stopce PDF, którą można wyłączyć jednym polem.

W TWOIM JĘZYKU
Hiszpański, angielski, francuski, niemiecki, włoski, portugalski (Brazylia i Portugalia), niderlandzki, polski, turecki, rosyjski, japoński, koreański i chiński (uproszczony i tradycyjny).

JAK UŻYWAĆ
1. Przypnij rozszerzenie do paska: ikona puzzla → pinezka. Po instalacji wyjaśnia to ekran powitalny.
2. Otwórz rozmowę na stronie AI.
3. Kliknij ikonę rozszerzenia (lub Alt+Shift+P).
4. Sprawdź przejrzysty widok, kliknij „Drukuj / Zapisz PDF” i wybierz „Zapisz jako PDF”.

ZASTOSOWANIA
• Zachowywanie pytań i odpowiedzi do nauki.
• Drukowanie przykładów kodu na zajęcia lub warsztaty.
• Eksport rozmowy do dokumentacji technicznej.
• Udostępnianie przejrzystego PDF klientom lub zespołowi.

PRYWATNOŚĆ
Rozszerzenie odczytuje kartę tylko po kliknięciu ikony. Wszystko jest przetwarzane w przeglądarce: rozmowy nie są wysyłane na żaden serwer, bez statystyk i usług zewnętrznych. W przeglądarce zapisuje tylko Twoje ustawienia i licznik użyć, aby od czasu do czasu zaprosić Cię do oceny lub darowizny (zawsze dobrowolnie).

OTWARTY KOD
{REPO}
Jeśli jakaś AI przestanie się dobrze wyświetlać (ich strony często się zmieniają), zgłoś to na stronie issues, a to naprawimy.

Stworzone przez Gofio Design. Niezależny projekt, niezwiązany z wymienionymi usługami.'''

D['tr'] = f'''Herhangi bir yapay zekâyla yaptığınız sohbetleri temiz ve okunaklı bir görünümde PDF olarak kaydedin veya yazdırın: menü, düğme ve kenar çubuğu olmadan.

Önceden yalnızca ChatGPT ile çalışıyordu; 2.0 sürümünden beri başlıca yapay zekâlarla ve her web sayfasıyla çalışır.

ŞUNLARLA ÇALIŞIR
{SITES}
• Diğer tüm siteler: sayfanın ana içeriğini yazdırır.
• Seçili metin: bir bölümü seçerseniz yalnızca o bölüm yazdırılır.

NE ELDE EDERSİNİZ
• Sorularınız ve yanıtlar, sırayla ve net biçimde ayrılmış.
• Site Prism, Highlight.js ya da başka bir sistem kullansın, sözdizimi vurgulu kod ve dilin adı.
• Tablolar, listeler, bağlantılar, görseller ve matematik formülleri.
• Sitenin parça parça yüklediği uzun sohbetler dâhil eksiksiz sohbetler.
• Koyu tema kullansanız bile her zaman açık ve okunaklı bir PDF.

YAZDIRMADAN ÖNCE AYARLAR
• Belge başlığını düzenleyin.
• Kendi mesajlarınızı gizleyip yalnızca yanıtları bırakın.
• Her mesajda kimin konuştuğunu gösterin veya gizleyin.
• Sıkı mod ve üç yazı boyutu.
• Ekranda okumak için koyu tema.
• PDF’nin altbilgisinde, bir kutuyla kaldırabileceğiniz küçük bir kaynak notu.

SİZİN DİLİNİZDE
İspanyolca, İngilizce, Fransızca, Almanca, İtalyanca, Portekizce (Brezilya ve Portekiz), Felemenkçe, Lehçe, Türkçe, Rusça, Japonca, Korece ve Çince (basitleştirilmiş ve geleneksel).

NASIL KULLANILIR
1. Uzantıyı araç çubuğuna sabitleyin: yapboz parçası simgesi → raptiye. Kurulumdan sonra bir karşılama ekranı bunu anlatır.
2. Sohbeti yapay zekânın sitesinde açın.
3. Uzantı simgesine tıklayın (veya Alt+Shift+P).
4. Temiz görünümü kontrol edin, “Yazdır / PDF kaydet”e tıklayın ve “PDF olarak kaydet”i seçin.

KULLANIM ÖRNEKLERİ
• Çalışmak için soruları ve yanıtları saklayın.
• Ders veya atölyeler için kod örnekleri yazdırın.
• Teknik dokümantasyon için bir sohbeti dışa aktarın.
• Müşterilerle veya ekiple temiz bir PDF paylaşın.

GİZLİLİK
Uzantı sekmeyi yalnızca simgeye tıkladığınızda okur. Her şey tarayıcınızda işlenir: sohbetleriniz hiçbir sunucuya gönderilmez, analiz veya üçüncü taraf hizmeti yoktur. Tarayıcınızda yalnızca tercihlerinizi ve bir kullanım sayacını saklar; bunu ara sıra sizi değerlendirmeye veya bağışa davet etmek için kullanır (her zaman isteğe bağlı).

AÇIK KAYNAK
{REPO}
Bir yapay zekâ sitesi düzgün görünmezse (siteler sık değişir), issues sayfasından bildirin, düzeltelim.

Gofio Design tarafından geliştirilmiştir. Bağımsız bir projedir; adı geçen hizmetlerle ilişkisi yoktur.'''

D['ru'] = f'''Сохраняйте в PDF или печатайте диалоги с любым ИИ в чистом, удобном для чтения виде: без меню, кнопок и боковых панелей.

Раньше расширение работало только с ChatGPT; с версии 2.0 оно работает с основными ИИ и с любой веб-страницей.

РАБОТАЕТ С
{SITES}
• Любым другим сайтом: печатает основное содержимое страницы.
• Выделенным текстом: если выделить фрагмент, будет напечатан только он.

ЧТО ВЫ ПОЛУЧАЕТЕ
• Ваши вопросы и ответы — по порядку и чётко разделённые.
• Код с подсветкой синтаксиса и названием языка — неважно, использует ли сайт Prism, Highlight.js или что-то другое.
• Таблицы, списки, ссылки, изображения и математические формулы.
• Полные диалоги, в том числе длинные, которые сайт подгружает частями.
• Всегда светлый и читаемый PDF, даже если вы пользуетесь тёмной темой.

НАСТРОЙКИ ПЕРЕД ПЕЧАТЬЮ
• Редактирование заголовка документа.
• Скрытие своих сообщений, чтобы оставить только ответы.
• Показ или скрытие того, кто говорит в каждом сообщении.
• Компактный режим и три размера шрифта.
• Тёмная тема для чтения на экране.
• Скромная подпись внизу PDF, которую можно отключить одной галочкой.

НА ВАШЕМ ЯЗЫКЕ
Испанский, английский, французский, немецкий, итальянский, португальский (Бразилия и Португалия), нидерландский, польский, турецкий, русский, японский, корейский и китайский (упрощённый и традиционный).

КАК ПОЛЬЗОВАТЬСЯ
1. Закрепите расширение на панели: значок пазла → булавка. После установки это объясняет экран приветствия.
2. Откройте диалог на сайте ИИ.
3. Нажмите значок расширения (или Alt+Shift+P).
4. Проверьте чистый вид, нажмите «Печать / Сохранить PDF» и выберите «Сохранить как PDF».

ДЛЯ ЧЕГО ПОДХОДИТ
• Сохранять вопросы и ответы для учёбы.
• Печатать примеры кода для занятий и воркшопов.
• Экспортировать диалог для технической документации.
• Делиться аккуратным PDF с клиентами или коллегами.

КОНФИДЕНЦИАЛЬНОСТЬ
Расширение читает вкладку, только когда вы нажимаете значок. Всё обрабатывается в браузере: ваши диалоги не отправляются ни на какие серверы, без аналитики и сторонних сервисов. В браузере сохраняются только ваши настройки и счётчик использований — чтобы иногда предложить оценить расширение или сделать пожертвование (всегда по желанию).

ОТКРЫТЫЙ КОД
{REPO}
Если какой-то ИИ перестал отображаться правильно (их сайты часто меняются), сообщите на странице issues, и мы всё исправим.

Разработано Gofio Design. Независимый проект, не связанный с упомянутыми сервисами.'''

D['ja'] = f'''あらゆる AI との会話を、メニューやボタン、サイドバーのない、すっきり読みやすい表示で PDF に保存・印刷できます。

以前は ChatGPT 専用でしたが、バージョン 2.0 から主要な AI とあらゆるウェブページに対応しました。

対応サービス
{SITES}
• そのほかのサイト: ページのメインコンテンツを印刷します。
• 選択したテキスト: 一部を選択すると、その部分だけを印刷します。

できること
• あなたの質問と回答を、順番どおりに見やすく区切って表示。
• シンタックスハイライト付きのコードと言語名（サイトが Prism、Highlight.js などのどれを使っていても対応）。
• 表、リスト、リンク、画像、数式。
• サイトが分割して読み込む長い会話も含め、会話全体。
• ダークテーマを使っていても、いつも明るく読みやすい PDF。

印刷前の設定
• 文書のタイトルを編集。
• 自分のメッセージを隠して回答だけを残す。
• 各メッセージの発言者を表示・非表示。
• コンパクト表示と 3 段階の文字サイズ。
• 画面で読むためのダークテーマ。
• PDF のフッターに控えめなクレジット（チェックボックスで外せます）。

多言語対応
スペイン語、英語、フランス語、ドイツ語、イタリア語、ポルトガル語（ブラジル・ポルトガル）、オランダ語、ポーランド語、トルコ語、ロシア語、日本語、韓国語、中国語（簡体字・繁体字）。

使い方
1. 拡張機能をツールバーに固定: パズルのアイコン → ピン。インストール後のようこそ画面でも説明します。
2. AI のサイトで会話を開きます。
3. 拡張機能のアイコンをクリック（または Alt+Shift+P）。
4. 表示を確認し、「印刷 / PDF 保存」をクリックして「PDF に保存」を選びます。

活用例
• 学習用に質問と回答を保存。
• 授業やワークショップ用にコード例を印刷。
• 技術ドキュメント用に会話をエクスポート。
• すっきりした PDF をクライアントやチームと共有。

プライバシー
拡張機能がタブを読み込むのは、アイコンをクリックしたときだけです。処理はすべてブラウザ内で行われ、会話がサーバーに送信されることはありません。分析ツールや第三者のサービスも使いません。ブラウザに保存するのは設定と利用回数のカウンターだけで、ときどき評価や寄付をお願いするために使います（いずれも任意）。

オープンソース
{REPO}
AI サイトの表示が崩れたら（サイトはよく変わります）、issues ページでお知らせください。修正します。

開発: Gofio Design。独立したプロジェクトであり、記載のサービスとは関係ありません。'''

D['ko'] = f'''어떤 AI와의 대화든 메뉴, 버튼, 사이드바 없이 깔끔하고 읽기 쉬운 화면으로 PDF로 저장하거나 인쇄하세요.

예전에는 ChatGPT에서만 작동했지만, 버전 2.0부터는 주요 AI와 모든 웹페이지에서 작동합니다.

지원 서비스
{SITES}
• 그 밖의 모든 사이트: 페이지의 주요 내용을 인쇄합니다.
• 선택한 텍스트: 일부를 선택하면 그 부분만 인쇄합니다.

이런 결과를 얻습니다
• 내 질문과 답변이 순서대로, 명확하게 구분되어 표시됩니다.
• 구문 강조와 언어 이름이 표시된 코드(사이트가 Prism, Highlight.js 등 무엇을 쓰든 지원).
• 표, 목록, 링크, 이미지, 수식.
• 사이트가 나누어 불러오는 긴 대화까지 포함한 전체 대화.
• 어두운 테마를 사용해도 항상 밝고 읽기 쉬운 PDF.

인쇄 전 설정
• 문서 제목 편집.
• 내 메시지를 숨기고 답변만 남기기.
• 각 메시지의 화자 표시 또는 숨기기.
• 간결한 모드와 세 가지 글자 크기.
• 화면에서 읽기 위한 어두운 테마.
• PDF 바닥글의 작은 출처 표시(체크박스로 끌 수 있음).

여러 언어 지원
스페인어, 영어, 프랑스어, 독일어, 이탈리아어, 포르투갈어(브라질·포르투갈), 네덜란드어, 폴란드어, 튀르키예어, 러시아어, 일본어, 한국어, 중국어(간체·번체).

사용 방법
1. 확장 프로그램을 툴바에 고정: 퍼즐 아이콘 → 고정핀. 설치 후 시작 화면에서도 안내합니다.
2. AI 사이트에서 대화를 엽니다.
3. 확장 프로그램 아이콘을 클릭합니다(또는 Alt+Shift+P).
4. 깔끔한 화면을 확인하고 ‘인쇄 / PDF 저장’을 클릭한 뒤 ‘PDF로 저장’을 선택합니다.

활용 예
• 공부용으로 질문과 답변 보관.
• 수업이나 워크숍용 코드 예제 인쇄.
• 기술 문서용으로 대화 내보내기.
• 고객이나 팀과 깔끔한 PDF 공유.

개인정보 보호
확장 프로그램은 아이콘을 클릭할 때만 탭을 읽습니다. 모든 처리는 브라우저에서 이루어지며 대화는 어떤 서버로도 전송되지 않습니다. 분석 도구나 제3자 서비스도 사용하지 않습니다. 브라우저에는 설정과 사용 횟수만 저장하며, 가끔 평가나 후원을 요청하는 데에만 사용합니다(항상 선택 사항).

오픈 소스
{REPO}
AI 사이트가 제대로 보이지 않으면(사이트는 자주 바뀝니다) issues 페이지에 알려 주세요. 고쳐 드리겠습니다.

개발: Gofio Design. 독립 프로젝트이며 언급된 서비스와 관련이 없습니다.'''

D['zh_CN'] = f'''以简洁易读的视图，将你与任何 AI 的对话保存为 PDF 或打印：没有菜单、按钮和侧边栏。

以前只支持 ChatGPT；从 2.0 版起，支持主流 AI 和任何网页。

支持
{SITES}
• 其他任何网站：打印页面的主要内容。
• 所选文本：选中一部分，就只打印这部分。

你将得到
• 你的提问和回答，按顺序清晰分隔。
• 带语法高亮和语言名称的代码（无论网站使用 Prism、Highlight.js 还是其他方案）。
• 表格、列表、链接、图片和数学公式。
• 完整对话，包括网站分段加载的长对话。
• 即使使用深色主题，PDF 也始终清晰易读。

打印前设置
• 编辑文档标题。
• 隐藏你的消息，只保留回答。
• 显示或隐藏每条消息的发言者。
• 紧凑模式和三种字号。
• 屏幕阅读用的深色主题。
• PDF 页脚的低调署名，可通过复选框关闭。

多语言
西班牙语、英语、法语、德语、意大利语、葡萄牙语（巴西和葡萄牙）、荷兰语、波兰语、土耳其语、俄语、日语、韩语和中文（简体和繁体）。

使用方法
1. 将扩展程序固定到工具栏：拼图图标 → 图钉。安装后的欢迎页面也会说明。
2. 在 AI 网站上打开对话。
3. 点击扩展程序图标（或按 Alt+Shift+P）。
4. 查看简洁视图，点击“打印 / 保存 PDF”，然后选择“另存为 PDF”。

适用场景
• 保存问答内容用于学习。
• 打印代码示例用于课堂或工作坊。
• 导出对话用于技术文档。
• 与客户或同事分享整洁的 PDF。

隐私
只有在你点击图标时，扩展程序才会读取标签页。所有处理都在浏览器中完成：你的对话不会发送到任何服务器，也不使用分析工具或第三方服务。浏览器中只保存你的设置和使用次数计数，用于偶尔邀请你评分或捐助（始终自愿）。

开源
{REPO}
如果某个 AI 网站显示不正常（这些网站经常改版），请在 issues 页面告诉我们，我们会修复。

由 Gofio Design 开发。独立项目，与所提及的服务无关。'''

D['zh_TW'] = f'''以簡潔易讀的檢視，將你與任何 AI 的對話儲存為 PDF 或列印：沒有選單、按鈕和側邊欄。

以前只支援 ChatGPT；從 2.0 版起，支援主流 AI 和任何網頁。

支援
{SITES}
• 其他任何網站：列印頁面的主要內容。
• 所選文字：選取一部分，就只列印這部分。

你將得到
• 你的提問和回答，依序清楚分隔。
• 具語法醒目顯示和語言名稱的程式碼（無論網站使用 Prism、Highlight.js 或其他方案）。
• 表格、清單、連結、圖片和數學公式。
• 完整對話，包括網站分段載入的長對話。
• 即使使用深色主題，PDF 也始終清晰易讀。

列印前設定
• 編輯文件標題。
• 隱藏你的訊息，只保留回答。
• 顯示或隱藏每則訊息的發言者。
• 緊湊模式和三種字級。
• 螢幕閱讀用的深色主題。
• PDF 頁尾的低調署名，可透過核取方塊關閉。

多語言
西班牙文、英文、法文、德文、義大利文、葡萄牙文（巴西和葡萄牙）、荷蘭文、波蘭文、土耳其文、俄文、日文、韓文和中文（簡體和繁體）。

使用方法
1. 將擴充功能固定到工具列：拼圖圖示 → 圖釘。安裝後的歡迎頁面也會說明。
2. 在 AI 網站上開啟對話。
3. 點選擴充功能圖示（或按 Alt+Shift+P）。
4. 檢查簡潔檢視，點選「列印 / 儲存 PDF」，然後選擇「另存為 PDF」。

適用情境
• 保存問答內容以便學習。
• 列印程式碼範例用於課堂或工作坊。
• 匯出對話用於技術文件。
• 與客戶或同事分享整潔的 PDF。

隱私
只有在你點選圖示時，擴充功能才會讀取分頁。所有處理都在瀏覽器中完成：你的對話不會傳送到任何伺服器，也不使用分析工具或第三方服務。瀏覽器中只儲存你的設定和使用次數計數，用於偶爾邀請你評分或捐款（始終自願）。

開放原始碼
{REPO}
如果某個 AI 網站顯示不正常（這些網站經常改版），請在 issues 頁面告訴我們，我們會修正。

由 Gofio Design 開發。獨立專案，與所提及的服務無關。'''

WORKS = {
 'es': '• Los principales asistentes de IA, como ChatGPT, Claude o Gemini.',
 'en': '• The main AI assistants, such as ChatGPT, Claude or Gemini.',
 'fr': '• Les principaux assistants d’IA, comme ChatGPT, Claude ou Gemini.',
 'de': '• Den wichtigsten KI-Assistenten, etwa ChatGPT, Claude oder Gemini.',
 'it': '• I principali assistenti di IA, come ChatGPT, Claude o Gemini.',
 'pt_BR': '• Os principais assistentes de IA, como ChatGPT, Claude ou Gemini.',
 'pt_PT': '• Os principais assistentes de IA, como o ChatGPT, o Claude ou o Gemini.',
 'nl': '• De belangrijkste AI-assistenten, zoals ChatGPT, Claude of Gemini.',
 'pl': '• Najważniejszymi asystentami AI, takimi jak ChatGPT, Claude czy Gemini.',
 'tr': '• ChatGPT, Claude veya Gemini gibi başlıca yapay zekâ asistanları.',
 'ru': '• Основными ИИ-ассистентами, например ChatGPT, Claude или Gemini.',
 'ja': '• ChatGPT、Claude、Gemini などの主要な AI アシスタント。',
 'ko': '• ChatGPT, Claude, Gemini 같은 주요 AI 어시스턴트.',
 'zh_CN': '• 主流 AI 助手，例如 ChatGPT、Claude 或 Gemini。',
 'zh_TW': '• 主流 AI 助理，例如 ChatGPT、Claude 或 Gemini。',
}
for _k in D:
    D[_k] = D[_k].replace(SITES, WORKS[_k])

# Rechazo «Keyword Stuffing» (2026-12-01): como mucho 5 IAs nombradas; la lista completa, por enlace.
SITES_URL = REPO + '#funciona-con'
SITES_LINK = {
 'es': f'• Lista completa de webs compatibles: {SITES_URL}',
 'en': f'• Full list of supported sites: {SITES_URL}',
 'fr': f'• Liste complète des sites compatibles : {SITES_URL}',
 'de': f'• Vollständige Liste der unterstützten Websites: {SITES_URL}',
 'it': f'• Elenco completo dei siti compatibili: {SITES_URL}',
 'pt_BR': f'• Lista completa de sites compatíveis: {SITES_URL}',
 'pt_PT': f'• Lista completa de sites compatíveis: {SITES_URL}',
 'nl': f'• Volledige lijst met ondersteunde sites: {SITES_URL}',
 'pl': f'• Pełna lista obsługiwanych stron: {SITES_URL}',
 'tr': f'• Desteklenen sitelerin tam listesi: {SITES_URL}',
 'ru': f'• Полный список поддерживаемых сайтов: {SITES_URL}',
 'ja': f'• 対応サイトの一覧: {SITES_URL}',
 'ko': f'• 지원 사이트 전체 목록: {SITES_URL}',
 'zh_CN': f'• 完整的支持网站列表：{SITES_URL}',
 'zh_TW': f'• 完整的支援網站清單：{SITES_URL}',
}
for _k in D:
    D[_k] = D[_k].replace(WORKS[_k], WORKS[_k] + '\n' + SITES_LINK[_k])

# 2.1.0: artefactos de Claude. Va en «Qué obtienes», antes de la última viñeta.
ARTIFACTS = {
 'es': '• Los artefactos de Claude que tengas abiertos: documentos, páginas y diseños.',
 'en': '• Claude artifacts you have open: documents, pages and designs.',
 'fr': '• Les artefacts de Claude ouverts à l’écran : documents, pages et designs.',
 'de': '• Geöffnete Artefakte von Claude: Dokumente, Seiten und Designs.',
 'it': '• Gli artefatti di Claude che hai aperti: documenti, pagine e design.',
 'pt_BR': '• Os artefatos do Claude que estiverem abertos: documentos, páginas e designs.',
 'pt_PT': '• Os artefactos do Claude que estiverem abertos: documentos, páginas e designs.',
 'nl': '• Geopende artefacten van Claude: documenten, pagina’s en ontwerpen.',
 'pl': '• Otwarte artefakty Claude’a: dokumenty, strony i projekty.',
 'tr': '• Claude’da açık olan Artifact’ler: belgeler, sayfalar ve tasarımlar.',
 'ru': '• Открытые артефакты Claude: документы, страницы и дизайны.',
 'ja': '• 開いている Claude のアーティファクト（ドキュメント、ページ、デザイン）。',
 'ko': '• 열려 있는 Claude 아티팩트(문서, 페이지, 디자인).',
 'zh_CN': '• 已打开的 Claude Artifacts（文档、页面和设计）。',
 'zh_TW': '• 已開啟的 Claude Artifacts（文件、頁面和設計）。',
}
for _k in D:
    _s = D[_k].split('\n\n')
    _l = _s[3].split('\n')
    _s[3] = '\n'.join(_l[:-1] + [ARTIFACTS[_k], _l[-1]])
    D[_k] = '\n\n'.join(_s)

# 2.2.8: segundo párrafo (en vez de «Antes funcionaba solo con ChatGPT…»), bloque con lo que va más allá del PDF
# y una frase más en la privacidad. Lo que aún está en pruebas lleva «(en pruebas)» en cada idioma.
INTRO = {
 'es': 'También en Markdown, en un .zip con sus imágenes, o pásalo a otra IA para seguir la conversación allí.',
 'en': 'Also as Markdown, as a .zip with its images, or pass it to another AI to carry on the conversation there.',
 'fr': 'Aussi en Markdown, en .zip avec ses images, ou transmettez-la à une autre IA pour y poursuivre la conversation.',
 'de': 'Auch als Markdown, als .zip mit den Bildern – oder geben Sie es an eine andere KI weiter, um das Gespräch dort fortzusetzen.',
 'it': 'Anche in Markdown, in un .zip con le immagini, o passala a un’altra IA per continuare lì la conversazione.',
 'pt_BR': 'Também em Markdown, em um .zip com as imagens, ou passe para outra IA e continue a conversa por lá.',
 'pt_PT': 'Também em Markdown, num .zip com as imagens, ou passe-a para outra IA e continue lá a conversa.',
 'nl': 'Ook als Markdown, als .zip met de afbeeldingen, of geef het door aan een andere AI om daar verder te praten.',
 'pl': 'Także w Markdown, w pliku .zip z obrazami albo przekaż ją innej AI, by tam kontynuować rozmowę.',
 'tr': 'Ayrıca Markdown olarak, görselleriyle birlikte .zip içinde ya da sohbete orada devam etmek için başka bir yapay zekâya aktararak.',
 'ru': 'А также в Markdown, в .zip с изображениями, или передайте диалог другому ИИ, чтобы продолжить его там.',
 'ja': 'Markdown や画像入りの .zip でも保存でき、別の AI に渡して会話を続けることもできます。',
 'ko': 'Markdown이나 이미지가 담긴 .zip으로도 저장하고, 다른 AI로 넘겨 대화를 이어 갈 수도 있습니다.',
 'zh_CN': '也可导出为 Markdown、带图片的 .zip，或交给另一个 AI 继续对话。',
 'zh_TW': '也可匯出為 Markdown、含圖片的 .zip，或交給另一個 AI 繼續對話。',
}
MORE = {
 'es': """MÁS QUE UN PDF
• Markdown: descarga el .md o cópialo, con las mismas opciones que el PDF.
• Un .zip con el .md, las imágenes, los diseños y los artefactos de Claude en archivos aparte (en pruebas).
• Pasa el chat a otra IA: elige tus IAs en «Mis IAs», pulsa la que quieras y pega el chat con el botón «Pegar aquí el chat». Nunca se envía nada sin ti (en pruebas).
• Otras ramas del chat: las versiones que salen al editar un mensaje o regenerar una respuesta (en pruebas).
• Proyectos de Claude Code: el chat del proyecto y sus hilos, y eliges cuáles incluir: todos, ninguno o uno a uno (en pruebas).""",
 'en': """MORE THAN A PDF
• Markdown: download the .md or copy it, with the same options as the PDF.
• A .zip with the .md, the images, the designs and Claude artifacts as separate files (in testing).
• Pass the chat to another AI: pick your AIs in "My AIs", click the one you want and paste the chat with the "Paste chat here" button. Nothing is ever sent without you (in testing).
• Other branches of the chat: the versions created when you edit a message or regenerate an answer (in testing).
• Claude Code projects: the project chat and its threads, and you choose which to include: all, none or one by one (in testing).""",
 'fr': """BIEN PLUS QU’UN PDF
• Markdown : téléchargez le .md ou copiez-le, avec les mêmes options que le PDF.
• Un .zip avec le .md, les images, les designs et les artefacts de Claude dans des fichiers séparés (en test).
• Transmettez le chat à une autre IA : choisissez vos IA dans « Mes IA », cliquez sur celle que vous voulez et collez le chat avec le bouton « Coller le chat ici ». Rien n’est jamais envoyé sans vous (en test).
• Autres branches du chat : les versions créées quand vous modifiez un message ou régénérez une réponse (en test).
• Projets Claude Code : le chat du projet et ses fils, en choisissant lesquels inclure : tous, aucun ou un par un (en test).""",
 'de': """MEHR ALS EIN PDF
• Markdown: Laden Sie die .md herunter oder kopieren Sie sie, mit denselben Optionen wie beim PDF.
• Eine .zip mit der .md, den Bildern, den Designs und den Artefakten von Claude als eigene Dateien (in der Testphase).
• Geben Sie den Chat an eine andere KI weiter: Wählen Sie Ihre KIs unter „Meine KIs“, klicken Sie auf die gewünschte und fügen Sie den Chat mit der Schaltfläche „Chat hier einfügen“ ein. Ohne Sie wird nie etwas gesendet (in der Testphase).
• Weitere Zweige des Chats: die Versionen, die beim Bearbeiten einer Nachricht oder beim Neugenerieren einer Antwort entstehen (in der Testphase).
• Claude-Code-Projekte: der Projekt-Chat und seine Threads, und Sie wählen, welche hinein sollen: alle, keine oder einzeln (in der Testphase).""",
 'it': """PIÙ DI UN PDF
• Markdown: scarica il .md o copialo, con le stesse opzioni del PDF.
• Un .zip con il .md, le immagini, i design e gli artefatti di Claude in file separati (in prova).
• Passa la chat a un’altra IA: scegli le tue IA in «Le mie IA», fai clic su quella che vuoi e incolla la chat con il pulsante «Incolla qui la chat». Non viene mai inviato nulla senza di te (in prova).
• Altri rami della chat: le versioni create quando modifichi un messaggio o rigeneri una risposta (in prova).
• Progetti di Claude Code: la chat del progetto e i suoi thread, scegliendo quali includere: tutti, nessuno o uno per uno (in prova).""",
 'pt_BR': """MAIS QUE UM PDF
• Markdown: baixe o .md ou copie, com as mesmas opções do PDF.
• Um .zip com o .md, as imagens, os designs e os artefatos do Claude em arquivos separados (em testes).
• Passe o chat para outra IA: escolha suas IAs em «Minhas IAs», clique na que quiser e cole o chat com o botão «Colar o chat aqui». Nada é enviado sem você (em testes).
• Outras ramificações do chat: as versões criadas ao editar uma mensagem ou gerar de novo uma resposta (em testes).
• Projetos do Claude Code: o chat do projeto e suas threads, e você escolhe quais incluir: todas, nenhuma ou uma a uma (em testes).""",
 'pt_PT': """MAIS DO QUE UM PDF
• Markdown: transfira o .md ou copie-o, com as mesmas opções do PDF.
• Um .zip com o .md, as imagens, os designs e os artefactos do Claude em ficheiros separados (em testes).
• Passe o chat para outra IA: escolha as suas IAs em «As minhas IAs», clique na que quiser e cole o chat com o botão «Colar o chat aqui». Nada é enviado sem si (em testes).
• Outros ramos do chat: as versões criadas ao editar uma mensagem ou ao gerar de novo uma resposta (em testes).
• Projetos do Claude Code: o chat do projeto e as suas threads, escolhendo quais incluir: todas, nenhuma ou uma a uma (em testes).""",
 'nl': """MEER DAN EEN PDF
• Markdown: download de .md of kopieer hem, met dezelfde opties als de pdf.
• Een .zip met de .md, de afbeeldingen, de ontwerpen en de artefacten van Claude als losse bestanden (in de testfase).
• Geef de chat door aan een andere AI: kies je AI’s bij ‘Mijn AI’s’, klik op de gewenste en plak de chat met de knop ‘Chat hier plakken’. Er wordt nooit iets verstuurd zonder jou (in de testfase).
• Andere vertakkingen van de chat: de versies die ontstaan als je een bericht bewerkt of een antwoord opnieuw laat maken (in de testfase).
• Claude Code-projecten: de projectchat en zijn threads, en jij kiest welke erin komen: alle, geen of één voor één (in de testfase).""",
 'pl': """WIĘCEJ NIŻ PDF
• Markdown: pobierz plik .md lub go skopiuj, z tymi samymi opcjami co PDF.
• Plik .zip z .md, obrazami, projektami i artefaktami Claude’a w osobnych plikach (w fazie testów).
• Przekaż czat innej AI: wybierz swoje AI w „Moje AI”, kliknij wybraną i wklej czat przyciskiem „Wklej tutaj czat”. Nic nie zostanie wysłane bez Ciebie (w fazie testów).
• Inne gałęzie czatu: wersje powstałe po edycji wiadomości lub ponownym wygenerowaniu odpowiedzi (w fazie testów).
• Projekty Claude Code: czat projektu i jego wątki; wybierasz, które dołączyć: wszystkie, żadne lub pojedynczo (w fazie testów).""",
 'tr': """PDF’TEN FAZLASI
• Markdown: .md dosyasını indirin veya kopyalayın; PDF ile aynı seçenekler geçerlidir.
• .md, görseller, tasarımlar ve Claude Artifact’leri ayrı dosyalar hâlinde bir .zip içinde (test aşamasında).
• Sohbeti başka bir yapay zekâya aktarın: «Yapay zekâlarım» bölümünden seçin, istediğinize tıklayın ve sohbeti «Sohbeti buraya yapıştır» düğmesiyle yapıştırın. Siz olmadan hiçbir şey gönderilmez (test aşamasında).
• Sohbetin diğer dalları: bir mesajı düzenlediğinizde veya yanıtı yeniden oluşturduğunuzda çıkan sürümler (test aşamasında).
• Claude Code projeleri: projenin sohbeti ve başlıkları; hangilerinin ekleneceğini siz seçersiniz: tümü, hiçbiri veya tek tek (test aşamasında).""",
 'ru': """БОЛЬШЕ, ЧЕМ PDF
• Markdown: скачайте .md или скопируйте его с теми же настройками, что и PDF.
• Архив .zip с .md, изображениями, дизайнами и артефактами Claude в отдельных файлах (в тестировании).
• Передайте чат другому ИИ: выберите свои ИИ в «Мои ИИ», нажмите нужный и вставьте чат кнопкой «Вставить чат сюда». Без вас ничего не отправляется (в тестировании).
• Другие ветки чата: версии, которые появляются, когда вы редактируете сообщение или заново генерируете ответ (в тестировании).
• Проекты Claude Code: чат проекта и его ветки обсуждения; вы выбираете, какие включить: все, ни одной или по одной (в тестировании).""",
 'ja': """PDF だけではありません
• Markdown：.md をダウンロードまたはコピー。PDF と同じオプションが使えます。
• .md、画像、デザイン、Claude のアーティファクトを別ファイルにまとめた .zip（テスト中）。
• 別の AI に会話を渡す：「マイ AI」で使う AI を選び、目的の AI をクリックして「ここにチャットを貼り付け」ボタンで貼り付けます。あなたの操作なしに送信されることはありません（テスト中）。
• チャットの別ブランチ：メッセージを編集したり回答を再生成したりしたときにできるバージョン（テスト中）。
• Claude Code のプロジェクト：プロジェクトのチャットとスレッド。含めるものを「すべて」「なし」または個別に選べます（テスト中）。""",
 'ko': """PDF 그 이상
• Markdown: .md를 다운로드하거나 복사하세요. PDF와 같은 옵션이 적용됩니다.
• .md, 이미지, 디자인, Claude 아티팩트를 따로 담은 .zip(테스트 중).
• 다른 AI로 대화 넘기기: '내 AI'에서 AI를 고르고 원하는 AI를 누른 뒤 '여기에 채팅 붙여넣기' 버튼으로 붙여 넣으세요. 사용자가 직접 하지 않으면 아무것도 전송되지 않습니다(테스트 중).
• 채팅의 다른 분기: 메시지를 수정하거나 답변을 다시 생성할 때 생기는 버전(테스트 중).
• Claude Code 프로젝트: 프로젝트 채팅과 스레드를 담고, 포함할 항목을 모두, 없음 또는 하나씩 고를 수 있습니다(테스트 중).""",
 'zh_CN': """不只是 PDF
• Markdown：下载 .md 或直接复制，选项与 PDF 相同。
• 一个 .zip：.md、图片、设计和 Claude Artifacts 分别存为单独的文件（测试中）。
• 把对话交给另一个 AI：在“我的 AI”中选好，点击想用的那个，再用“在此粘贴聊天”按钮粘贴。没有你的操作，绝不会发送任何内容（测试中）。
• 对话的其他分支：编辑消息或重新生成回答时产生的版本（测试中）。
• Claude Code 项目：项目对话及其线程，可选择包含全部、无或逐个勾选（测试中）。""",
 'zh_TW': """不只是 PDF
• Markdown：下載 .md 或直接複製，選項與 PDF 相同。
• 一個 .zip：.md、圖片、設計和 Claude Artifacts 分別存成獨立檔案（測試中）。
• 把對話交給另一個 AI：在「我的 AI」中選好，點選想用的那個，再用「在此貼上聊天」按鈕貼上。沒有你的操作，絕不會傳送任何內容（測試中）。
• 對話的其他分支：編輯訊息或重新產生回答時出現的版本（測試中）。
• Claude Code 專案：專案對話及其討論串，可選擇包含全部、無或逐一勾選（測試中）。""",
}
PRIV = {
 'es': 'Cuando pasas un chat a otra IA, solo va a la web que tú eliges y no se envía hasta que tú lo envías.',
 'en': 'When you pass a chat to another AI, it only goes to the site you choose and is not sent until you send it.',
 'fr': 'Quand vous transmettez un chat à une autre IA, il ne va que sur le site que vous choisissez et n’est envoyé que lorsque vous l’envoyez.',
 'de': 'Wenn Sie einen Chat an eine andere KI weitergeben, landet er nur auf der Website, die Sie wählen, und wird erst gesendet, wenn Sie ihn senden.',
 'it': 'Quando passi una chat a un’altra IA, va solo sul sito che scegli e non viene inviata finché non la invii tu.',
 'pt_BR': 'Quando você passa um chat para outra IA, ele só vai para o site que você escolher e só é enviado quando você enviar.',
 'pt_PT': 'Quando passa um chat para outra IA, ele só vai para o site que escolher e só é enviado quando o enviar.',
 'nl': 'Geef je een chat door aan een andere AI, dan gaat hij alleen naar de site die jij kiest en wordt hij pas verstuurd als jij hem verstuurt.',
 'pl': 'Gdy przekazujesz czat innej AI, trafia on tylko na wybraną przez Ciebie stronę i nie zostaje wysłany, dopóki sam go nie wyślesz.',
 'tr': 'Bir sohbeti başka bir yapay zekâya aktardığınızda yalnızca seçtiğiniz siteye gider ve siz gönderene kadar gönderilmez.',
 'ru': 'Когда вы передаёте чат другому ИИ, он попадает только на выбранный вами сайт и не отправляется, пока вы сами его не отправите.',
 'ja': '会話を別の AI に渡すときは、あなたが選んだサイトにだけ貼り付けられ、あなたが送信するまで送信されません。',
 'ko': '다른 AI로 대화를 넘기면 사용자가 고른 사이트에만 붙여 넣어지며, 직접 보내기 전에는 전송되지 않습니다.',
 'zh_CN': '把对话交给另一个 AI 时，它只会进入你选择的网站，在你自己发送之前不会被发送。',
 'zh_TW': '把對話交給另一個 AI 時，它只會進入你選擇的網站，在你自己送出之前不會被傳送。',
}
for _k in D:
    _s = D[_k].split('\n\n')
    _s[1] = INTRO[_k]
    _i = next(i for i, b in enumerate(_s) if b == _s[3])  # QUÉ OBTIENES
    _s.insert(_i + 1, MORE[_k] + f'\n{SHOTS[_k][1]}: {SHOTS_URL.format(lang=_k)}')
    _j = next(i for i, b in enumerate(_s) if b.split('\n')[1:2] == [REPO]) - 1  # bloque de privacidad, justo antes del código abierto
    _s[_j] = _s[_j] + SEP(_k) + PRIV[_k]
    D[_k] = '\n\n'.join(_s)

# 2.2.10: lo que nos distingue, al principio (pedido del usuario): imágenes y artefactos, gratis y de código abierto
FREE = {
 'es': 'Exporta también las imágenes y los artefactos de Claude. Gratis, sin límites y de código abierto.',
 'en': 'It also exports images and Claude artifacts. Free, unlimited and open source.',
 'fr': 'Exporte aussi les images et les artefacts de Claude. Gratuite, sans limite et open source.',
 'de': 'Exportiert auch Bilder und Artefakte von Claude. Kostenlos, unbegrenzt und Open Source.',
 'it': 'Esporta anche le immagini e gli artefatti di Claude. Gratis, senza limiti e open source.',
 'pt_BR': 'Exporta também as imagens e os artefatos do Claude. Grátis, sem limites e de código aberto.',
 'pt_PT': 'Exporta também as imagens e os artefactos do Claude. Grátis, sem limites e de código aberto.',
 'nl': 'Exporteert ook afbeeldingen en artefacten van Claude. Gratis, onbeperkt en open source.',
 'pl': 'Eksportuje też obrazy i artefakty Claude’a. Za darmo, bez limitów i z otwartym kodem.',
 'tr': 'Görselleri ve Claude Artifact’lerini de dışa aktarır. Ücretsiz, sınırsız ve açık kaynak.',
 'ru': 'Экспортирует также изображения и артефакты Claude. Бесплатно, без ограничений и с открытым кодом.',
 'ja': '画像や Claude のアーティファクトも書き出せます。無料、無制限、オープンソースです。',
 'ko': '이미지와 Claude 아티팩트도 내보냅니다. 무료이고 제한이 없으며 오픈 소스입니다.',
 'zh_CN': '还能导出图片和 Claude Artifacts。免费、无限制、开源。',
 'zh_TW': '還能匯出圖片和 Claude Artifacts。免費、無限制、開源。',
}
TOC = {
 'es': '• Índice con enlaces al principio del PDF y del .md, para saltar a cada pregunta.',
 'en': '• A clickable table of contents at the top of the PDF and the .md, to jump to each question.',
 'fr': '• Une table des matières cliquable en tête du PDF et du .md, pour aller à chaque question.',
 'de': '• Ein anklickbares Inhaltsverzeichnis am Anfang von PDF und .md, um zu jeder Frage zu springen.',
 'it': '• Un indice cliccabile all’inizio del PDF e del .md, per saltare a ogni domanda.',
 'pt_BR': '• Um índice clicável no início do PDF e do .md, para ir direto a cada pergunta.',
 'pt_PT': '• Um índice clicável no início do PDF e do .md, para saltar para cada pergunta.',
 'nl': '• Een klikbare inhoudsopgave bovenaan de pdf en de .md, om naar elke vraag te springen.',
 'pl': '• Klikalny spis treści na początku PDF i .md, by przejść do każdego pytania.',
 'tr': '• PDF ve .md dosyasının başında, her soruya atlamak için tıklanabilir içindekiler.',
 'ru': '• Кликабельное оглавление в начале PDF и .md, чтобы перейти к любому вопросу.',
 'ja': '• PDF と .md の先頭にクリックできる目次。各質問へジャンプできます。',
 'ko': '• PDF와 .md 맨 앞에 클릭할 수 있는 목차가 있어 각 질문으로 바로 이동할 수 있습니다.',
 'zh_CN': '• PDF 和 .md 开头有可点击的目录，可直接跳到每个问题。',
 'zh_TW': '• PDF 和 .md 開頭有可點選的目錄，可直接跳到每個問題。',
}
for _k in D:
    _s = D[_k].split('\n\n')
    _s[1] = _s[1] + SEP(_k) + FREE[_k]
    _i = next(i for i, b in enumerate(_s) if b.startswith(MORE[_k].split('\n')[0]))
    _l = _s[_i].split('\n')
    _l.insert(2, TOC[_k])  # después de Markdown
    _s[_i] = '\n'.join(_l)
    D[_k] = '\n\n'.join(_s)

NAMES = {'es': 'Español', 'en': 'English', 'fr': 'Français (French)', 'de': 'Deutsch (German)', 'it': 'Italiano (Italian)',
         'pt_BR': 'Português – Brasil', 'pt_PT': 'Português – Portugal', 'nl': 'Nederlands (Dutch)', 'pl': 'Polski (Polish)',
         'tr': 'Türkçe (Turkish)', 'ru': 'Русский (Russian)', 'ja': '日本語 (Japanese)', 'ko': '한국어 (Korean)',
         'zh_CN': '中文简体 (Chinese, China)', 'zh_TW': '中文繁體 (Chinese, Taiwan)'}

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, '..', 'store')
    os.makedirs(os.path.join(out, 'descripciones'), exist_ok=True)
    blocks = []
    for k, text in D.items():
        assert len(text) <= 9700, (k, len(text))  # la consola no admite más de 10.000 por idioma
        open(os.path.join(out, 'descripciones', f'{k}.txt'), 'w', encoding='utf-8').write(text)
        blocks.append(f'''<section id="{k}"><header><h2>{NAMES[k]}</h2><span>{len(text)} caracteres</span>
<button type="button" data-target="t-{k}">Copiar</button></header>
<textarea id="t-{k}" readonly rows="14">{html.escape(text)}</textarea></section>''')
    nav = ' · '.join(f'<a href="#{k}">{NAMES[k].split(" (")[0]}</a>' for k in D)
    page = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>IA → PDF · Descripciones para la Chrome Web Store</title>
<style>
body{{margin:0;background:#f4f6fa;color:#1f2328;font:15px/1.5 "Segoe UI",system-ui,sans-serif}}
main{{max-width:900px;margin:0 auto;padding:32px 20px 60px}}
h1{{font-size:24px;margin:0 0 6px}} .intro{{color:#57606a;margin:0 0 14px}}
nav{{position:sticky;top:0;background:#f4f6fa;padding:10px 0;font-size:13.5px;line-height:1.9;z-index:2;border-bottom:1px solid #dde3ea}}
nav a{{color:#1a73e8;text-decoration:none}}
section{{background:#fff;border:1px solid #dde3ea;border-radius:12px;padding:14px 16px;margin-top:16px}}
section header{{display:flex;align-items:center;gap:12px}} h2{{font-size:17px;margin:0;flex:1}}
section header span{{color:#8b949e;font-size:12.5px}}
button{{font:inherit;font-weight:600;color:#fff;background:#1a73e8;border:0;border-radius:99px;padding:6px 16px;cursor:pointer}}
button.ok{{background:#1e8e3e}}
textarea{{width:100%;box-sizing:border-box;margin-top:10px;font:13px/1.5 ui-monospace,Consolas,monospace;border:1px solid #dde3ea;border-radius:8px;padding:10px;resize:vertical;background:#fafbfc}}
</style></head><body><main>
<h1>IA → PDF · Descripciones para la Chrome Web Store</h1>
<p class="intro">En la ficha (Store listing), elige cada idioma en el selector de arriba, pega su descripción y guarda. Cada idioma de la consola tiene su propia descripción (quien visita la ficha ve la de su idioma; si no hay, la española). Todas dicen lo mismo que la española, para evitar el aviso de «Mismatching metadata».</p>
<nav>{nav}</nav>
{''.join(blocks)}
</main>
<script>
document.querySelectorAll('button[data-target]').forEach(b=>b.addEventListener('click',async()=>{{
  const t=document.getElementById(b.dataset.target);
  try{{await navigator.clipboard.writeText(t.value)}}catch(e){{t.select();document.execCommand('copy')}}
  b.textContent='Copiado ✓';b.classList.add('ok');setTimeout(()=>{{b.textContent='Copiar';b.classList.remove('ok')}},1800);
}}));
</script></body></html>'''
    open(os.path.join(out, 'descripciones.html'), 'w', encoding='utf-8').write(page)
    print('OK', len(D), 'idiomas')
