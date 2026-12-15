# Fuente única de los textos de la extensión en todos los idiomas.
# Genera extension/_locales/<idioma>/messages.json
#   python3 tools/locales.py
import json, os

KEYS = ['extName', 'extShortName', 'extDescription', 'actionTitle', 'badgeError', 'printTitle', 'printButton',
        'optPrompts', 'optLabels', 'optCompact', 'optDark', 'optCredit', 'optFont', 'fontSmall', 'fontNormal', 'fontLarge',
        'roleUser', 'roleAssistant', 'roleContent', 'messagesCount', 'modeSelection', 'modePage', 'notFound',
        'printHint', 'source', 'creditText',
        'welcomeKicker', 'welcomeLead', 'artExtensions', 'step1Title', 'step1Text', 'step2Title', 'step2Text',
        'step3Title', 'step3Text', 'tipsTitle', 'tipShortcut', 'tipSelection', 'tipOther', 'welcomePrivacy',
        'welcomeRepo', 'moreLink', 'moreUrl',
        'reviewTitle', 'reviewText', 'reviewButton', 'reviewLater', 'reviewNever',
        'donateTitle', 'donateText', 'donateButton', 'donateLater', 'artifactAsk', 'artifactButton', 'moreExtensions', 'supportProject',
        'mdDownload', 'mdCopy', 'mdCopied', 'mdImage', 'mdDesign', 'mdCredit', 'zipDownload', 'zipHint', 'optBranches', 'branchesTitle', 'branchHead', 'optThreads', 'threadsTitle', 'pickAll', 'pickNone', 'beta', 'betaHint', 'shareButton', 'shareLead', 'shareText', 'shareCopy', 'shareCopied', 'shareMail', 'shareMore', 'toc', 'supportTitle', 'supportText', 'supportDonate', 'supportRate', 'supportIdeas',
        'sendTo', 'myAis', 'myAisHint', 'otherMode', 'reuseTab', 'addHandoff', 'noTargets', 'handoffPrompt', 'handoffCode', 'pasteHere', 'pasteClose', 'sentButton', 'sentClipboard', 'optionsTitle', 'step4Title', 'step4Text', 'tipOptions', 'roadmapTitle', 'roadmap1', 'roadmap2', 'roadmap3', 'roadmapIdeas', 'historyTitle', 'history2212', 'history2211', 'history2210', 'history229', 'history227', 'history226', 'history225', 'history220', 'history213', 'history212', 'history211', 'history210', 'history200', 'navBack', 'navNext', 'navFinish', 'doneTitle', 'doneLead', 'pinHint', 'pinDone', 'panelNote', 'privacyTitle', 'permNote', 'step3Send', 'stepAisPanel', 'openAisPanel', 'aisHere', 'panelDone', 'step2Typing']

EXT_ES = 'https://gofiodesign.eu/extensiones.html'
EXT_EN = 'https://gofiodesign.eu/extensions.html'
EXT_DE = 'https://gofiodesign.eu/erweiterungen.html'
EXT_FR = 'https://gofiodesign.eu/extensions-fr.html'

L = {}

L['es'] = dict(
  extName='IA → PDF · MD · IA', extShortName='IA → PDF · MD · IA',
  extDescription='Guarda tus chats de ChatGPT, Claude o Gemini en PDF o Markdown, con código e imágenes, o pásalos a otra IA para seguir allí.',
  actionTitle='Imprimir esta conversación (Alt+Shift+P)', badgeError='No se puede imprimir esta página',
  printTitle='Vista de impresión', printButton='Imprimir / Guardar PDF',
  optPrompts='Mostrar mis mensajes', optLabels='Mostrar quién habla', optCompact='Compacto', optDark='Tema oscuro en pantalla',
  optCredit='Crédito al pie', optFont='Tamaño', fontSmall='Pequeño', fontNormal='Normal', fontLarge='Grande',
  roleUser='Tú', roleAssistant='IA', roleContent='Contenido', messagesCount='$COUNT$ mensajes',
  modeSelection='Texto seleccionado', modePage='Contenido de la página (sitio no reconocido)',
  notFound='No se ha encontrado la conversación. Vuelve a pulsar el icono de la extensión en la pestaña del chat.',
  printHint='En el diálogo de impresión elige «Guardar como PDF» como destino.', source='Fuente', creditText='Generado con',
  welcomeKicker='Ya está instalada',
  welcomeLead='Guarda en PDF o imprime tus conversaciones con cualquier IA en una vista limpia, sin menús ni botones. Así se usa, en tres pasos:',
  artExtensions='Extensiones',
  step1Title='Fija la extensión en la barra',
  step1Text='Pulsa el icono de la <strong>pieza de puzle</strong> arriba a la derecha de Chrome y después la <strong>chincheta</strong> junto a «IA → PDF · MD · IA». Así el icono quedará siempre visible.',
  step2Title='Abre el chat y pulsa el icono',
  step2Text='Carga en la web de la IA la conversación que quieres guardar y pulsa el icono de la extensión. Recorrerá el chat completo, también si es largo.',
  step3Title='Guarda el PDF',
  step3Text='Se abre una pestaña con la vista limpia. Ajusta lo que quieras (título, tamaño, mostrar u ocultar tus mensajes) y pulsa <strong>Imprimir / Guardar PDF</strong>. En el destino elige «Guardar como PDF».',
  tipsTitle='Trucos',
  tipShortcut='Atajo de teclado: <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (en Mac, <kbd>Option</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>).',
  tipSelection='Si seleccionas un trozo de texto antes de pulsar el icono, se imprime solo esa parte.',
  tipOther='En webs que no son chats de IA, imprime el contenido principal de la página.',
  welcomePrivacy='La extensión solo lee la pestaña cuando pulsas el icono. Todo se procesa en tu navegador y nada se envía a ningún servidor.',
  welcomeRepo='Código abierto en GitHub', moreLink='Más extensiones · Apoya el proyecto ♥', moreUrl=EXT_ES,
  reviewTitle='¿Te está siendo útil?', reviewText='Una valoración en la Chrome Web Store ayuda a que otras personas la encuentren.',
  reviewButton='Valorar la extensión', reviewLater='Ahora no', reviewNever='No volver a mostrar',
  donateTitle='¡Gracias por usarla todo este tiempo!',
  donateText='Esta extensión es gratuita y sin anuncios. Si te ha resultado útil, una donación voluntaria ayuda a mantenerla y a crear nuevas herramientas.',
  donateButton='Colaborar con una donación', donateLater='Ahora no')

L['en'] = dict(
  extName='AI → PDF · MD · AI', extShortName='AI → PDF · MD · AI',
  extDescription='Save your ChatGPT, Claude or Gemini chats as PDF or Markdown, with code and images, or pass them to another AI to carry on.',
  actionTitle='Print this conversation (Alt+Shift+P)', badgeError="This page can't be printed",
  printTitle='Print view', printButton='Print / Save PDF',
  optPrompts='Show my messages', optLabels='Show who is speaking', optCompact='Compact', optDark='Dark theme on screen',
  optCredit='Footer credit', optFont='Size', fontSmall='Small', fontNormal='Normal', fontLarge='Large',
  roleUser='You', roleAssistant='AI', roleContent='Content', messagesCount='$COUNT$ messages',
  modeSelection='Selected text', modePage='Page content (site not recognised)',
  notFound='Conversation not found. Click the extension icon again on the chat tab.',
  printHint='In the print dialog choose “Save as PDF” as the destination.', source='Source', creditText='Made with',
  welcomeKicker='Installed and ready',
  welcomeLead='Save as PDF or print your conversations with any AI in a clean view, without menus or buttons. Here is how, in three steps:',
  artExtensions='Extensions',
  step1Title='Pin the extension to the toolbar',
  step1Text='Click the <strong>puzzle piece</strong> icon at the top right of Chrome, then the <strong>pin</strong> next to “AI → PDF · MD · AI”. The icon will then always be visible.',
  step2Title='Open the chat and click the icon',
  step2Text="Load the conversation you want to save on the AI's website and click the extension icon. It goes through the whole chat, even long ones.",
  step3Title='Save the PDF',
  step3Text='A tab opens with the clean view. Adjust what you like (title, size, show or hide your messages) and click <strong>Print / Save PDF</strong>. As the destination choose “Save as PDF”.',
  tipsTitle='Tips',
  tipShortcut='Keyboard shortcut: <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (on Mac, <kbd>Option</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>).',
  tipSelection='If you select some text before clicking the icon, only that part is printed.',
  tipOther="On websites that aren't AI chats, it prints the main content of the page.",
  welcomePrivacy='The extension only reads the tab when you click the icon. Everything is processed in your browser and nothing is sent to any server.',
  welcomeRepo='Open source on GitHub', moreLink='More extensions · Support the project ♥', moreUrl=EXT_EN,
  reviewTitle='Finding it useful?', reviewText='A rating on the Chrome Web Store helps other people find it.',
  reviewButton='Rate the extension', reviewLater='Not now', reviewNever="Don't show again",
  donateTitle='Thanks for using it all this time!',
  donateText='This extension is free and ad-free. If it has been useful to you, a voluntary donation helps keep it going and build new tools.',
  donateButton='Support with a donation', donateLater='Not now')

L['fr'] = dict(
  extName='IA → PDF · MD · IA', extShortName='IA → PDF · MD · IA',
  extDescription='Enregistrez vos chats ChatGPT, Claude ou Gemini en PDF ou Markdown, code et images inclus, ou passez-les à une autre IA.',
  actionTitle='Imprimer cette conversation (Alt+Maj+P)', badgeError='Impossible d’imprimer cette page',
  printTitle='Aperçu avant impression', printButton='Imprimer / Enregistrer en PDF',
  optPrompts='Afficher mes messages', optLabels='Afficher qui parle', optCompact='Compact', optDark='Thème sombre à l’écran',
  optCredit='Mention en pied de page', optFont='Taille', fontSmall='Petite', fontNormal='Normale', fontLarge='Grande',
  roleUser='Vous', roleAssistant='IA', roleContent='Contenu', messagesCount='$COUNT$ messages',
  modeSelection='Texte sélectionné', modePage='Contenu de la page (site non reconnu)',
  notFound='Conversation introuvable. Cliquez de nouveau sur l’icône de l’extension dans l’onglet du chat.',
  printHint='Dans la boîte d’impression, choisissez « Enregistrer au format PDF » comme destination.', source='Source', creditText='Créé avec',
  welcomeKicker='C’est installé',
  welcomeLead='Enregistrez en PDF ou imprimez vos conversations avec n’importe quelle IA dans une vue épurée, sans menus ni boutons. Voici comment, en trois étapes :',
  artExtensions='Extensions',
  step1Title='Épinglez l’extension dans la barre',
  step1Text='Cliquez sur l’icône de la <strong>pièce de puzzle</strong> en haut à droite de Chrome, puis sur l’<strong>épingle</strong> à côté de « IA → PDF · MD · IA ». L’icône restera toujours visible.',
  step2Title='Ouvrez le chat et cliquez sur l’icône',
  step2Text='Affichez sur le site de l’IA la conversation à enregistrer et cliquez sur l’icône de l’extension. Elle parcourt tout le chat, même long.',
  step3Title='Enregistrez le PDF',
  step3Text='Un onglet s’ouvre avec la vue épurée. Ajustez ce que vous voulez (titre, taille, afficher ou masquer vos messages) et cliquez sur <strong>Imprimer / Enregistrer en PDF</strong>. Comme destination, choisissez « Enregistrer au format PDF ».',
  tipsTitle='Astuces',
  tipShortcut='Raccourci clavier : <kbd>Alt</kbd>+<kbd>Maj</kbd>+<kbd>P</kbd> (sur Mac, <kbd>Option</kbd>+<kbd>Maj</kbd>+<kbd>P</kbd>).',
  tipSelection='Si vous sélectionnez un passage avant de cliquer sur l’icône, seul ce passage est imprimé.',
  tipOther='Sur les sites qui ne sont pas des chats d’IA, elle imprime le contenu principal de la page.',
  welcomePrivacy='L’extension ne lit l’onglet que lorsque vous cliquez sur l’icône. Tout est traité dans votre navigateur et rien n’est envoyé à un serveur.',
  welcomeRepo='Code source sur GitHub', moreLink='Plus d’extensions · Soutenir le projet ♥', moreUrl=EXT_FR,
  reviewTitle='Elle vous est utile ?', reviewText='Une note sur le Chrome Web Store aide d’autres personnes à la trouver.',
  reviewButton='Noter l’extension', reviewLater='Plus tard', reviewNever='Ne plus afficher',
  donateTitle='Merci de l’utiliser depuis tout ce temps !',
  donateText='Cette extension est gratuite et sans publicité. Si elle vous a été utile, un don volontaire aide à la maintenir et à créer de nouveaux outils.',
  donateButton='Faire un don', donateLater='Plus tard')

L['de'] = dict(
  extName='KI → PDF · MD · KI', extShortName='KI → PDF · MD · KI',
  extDescription='Chats aus ChatGPT, Claude oder Gemini als PDF oder Markdown speichern, mit Code und Bildern, oder an eine andere KI weitergeben.',
  actionTitle='Dieses Gespräch drucken (Alt+Umschalt+P)', badgeError='Diese Seite kann nicht gedruckt werden',
  printTitle='Druckansicht', printButton='Drucken / Als PDF speichern',
  optPrompts='Meine Nachrichten zeigen', optLabels='Sprecher zeigen', optCompact='Kompakt', optDark='Dunkles Design am Bildschirm',
  optCredit='Hinweis in der Fußzeile', optFont='Größe', fontSmall='Klein', fontNormal='Normal', fontLarge='Groß',
  roleUser='Sie', roleAssistant='KI', roleContent='Inhalt', messagesCount='$COUNT$ Nachrichten',
  modeSelection='Markierter Text', modePage='Seiteninhalt (Website nicht erkannt)',
  notFound='Gespräch nicht gefunden. Klicken Sie im Chat-Tab erneut auf das Symbol der Erweiterung.',
  printHint='Wählen Sie im Druckdialog „Als PDF speichern“ als Ziel.', source='Quelle', creditText='Erstellt mit',
  welcomeKicker='Fertig installiert',
  welcomeLead='Speichern oder drucken Sie Ihre Gespräche mit jeder KI als PDF – in einer sauberen Ansicht ohne Menüs und Schaltflächen. So geht es, in drei Schritten:',
  artExtensions='Erweiterungen',
  step1Title='Erweiterung an die Leiste anheften',
  step1Text='Klicken Sie oben rechts in Chrome auf das <strong>Puzzleteil</strong> und dann auf die <strong>Stecknadel</strong> neben „KI → PDF · MD · KI“. So bleibt das Symbol immer sichtbar.',
  step2Title='Chat öffnen und auf das Symbol klicken',
  step2Text='Öffnen Sie auf der Website der KI das Gespräch, das Sie speichern möchten, und klicken Sie auf das Symbol. Der ganze Chat wird erfasst, auch lange.',
  step3Title='PDF speichern',
  step3Text='Ein Tab mit der sauberen Ansicht öffnet sich. Passen Sie an, was Sie möchten (Titel, Größe, eigene Nachrichten zeigen oder ausblenden), und klicken Sie auf <strong>Drucken / Als PDF speichern</strong>. Als Ziel „Als PDF speichern“ wählen.',
  tipsTitle='Tipps',
  tipShortcut='Tastenkürzel: <kbd>Alt</kbd>+<kbd>Umschalt</kbd>+<kbd>P</kbd> (auf dem Mac <kbd>Option</kbd>+<kbd>Umschalt</kbd>+<kbd>P</kbd>).',
  tipSelection='Wenn Sie vor dem Klick Text markieren, wird nur dieser Teil gedruckt.',
  tipOther='Auf Websites, die keine KI-Chats sind, wird der Hauptinhalt der Seite gedruckt.',
  welcomePrivacy='Die Erweiterung liest den Tab nur, wenn Sie auf das Symbol klicken. Alles wird in Ihrem Browser verarbeitet, nichts wird an einen Server gesendet.',
  welcomeRepo='Quellcode auf GitHub', moreLink='Weitere Erweiterungen · Projekt unterstützen ♥', moreUrl=EXT_DE,
  reviewTitle='Ist sie Ihnen nützlich?', reviewText='Eine Bewertung im Chrome Web Store hilft anderen, sie zu finden.',
  reviewButton='Erweiterung bewerten', reviewLater='Jetzt nicht', reviewNever='Nicht mehr anzeigen',
  donateTitle='Danke, dass Sie sie schon so lange nutzen!',
  donateText='Diese Erweiterung ist kostenlos und werbefrei. Wenn sie Ihnen geholfen hat, unterstützt eine freiwillige Spende die Pflege und neue Werkzeuge.',
  donateButton='Mit einer Spende unterstützen', donateLater='Jetzt nicht')

L['it'] = dict(
  extName='IA → PDF · MD · IA', extShortName='IA → PDF · MD · IA',
  extDescription='Salva le chat di ChatGPT, Claude o Gemini in PDF o Markdown, con codice e immagini, o passale a un’altra IA per continuare.',
  actionTitle='Stampa questa conversazione (Alt+Maiusc+P)', badgeError='Impossibile stampare questa pagina',
  printTitle='Anteprima di stampa', printButton='Stampa / Salva PDF',
  optPrompts='Mostra i miei messaggi', optLabels='Mostra chi parla', optCompact='Compatto', optDark='Tema scuro a schermo',
  optCredit='Credito a piè di pagina', optFont='Dimensione', fontSmall='Piccola', fontNormal='Normale', fontLarge='Grande',
  roleUser='Tu', roleAssistant='IA', roleContent='Contenuto', messagesCount='$COUNT$ messaggi',
  modeSelection='Testo selezionato', modePage='Contenuto della pagina (sito non riconosciuto)',
  notFound='Conversazione non trovata. Fai di nuovo clic sull’icona dell’estensione nella scheda della chat.',
  printHint='Nella finestra di stampa scegli «Salva come PDF» come destinazione.', source='Fonte', creditText='Creato con',
  welcomeKicker='Installazione completata',
  welcomeLead='Salva in PDF o stampa le tue conversazioni con qualsiasi IA in una vista pulita, senza menu né pulsanti. Ecco come, in tre passi:',
  artExtensions='Estensioni',
  step1Title='Fissa l’estensione nella barra',
  step1Text='Fai clic sull’icona del <strong>pezzo di puzzle</strong> in alto a destra in Chrome e poi sulla <strong>puntina</strong> accanto a «IA → PDF · MD · IA». Così l’icona resterà sempre visibile.',
  step2Title='Apri la chat e fai clic sull’icona',
  step2Text='Apri sul sito dell’IA la conversazione da salvare e fai clic sull’icona dell’estensione. Percorre tutta la chat, anche se è lunga.',
  step3Title='Salva il PDF',
  step3Text='Si apre una scheda con la vista pulita. Regola ciò che vuoi (titolo, dimensione, mostrare o nascondere i tuoi messaggi) e fai clic su <strong>Stampa / Salva PDF</strong>. Come destinazione scegli «Salva come PDF».',
  tipsTitle='Suggerimenti',
  tipShortcut='Scorciatoia da tastiera: <kbd>Alt</kbd>+<kbd>Maiusc</kbd>+<kbd>P</kbd> (su Mac, <kbd>Option</kbd>+<kbd>Maiusc</kbd>+<kbd>P</kbd>).',
  tipSelection='Se selezioni una parte del testo prima di fare clic sull’icona, viene stampata solo quella parte.',
  tipOther='Sui siti che non sono chat di IA, stampa il contenuto principale della pagina.',
  welcomePrivacy='L’estensione legge la scheda solo quando fai clic sull’icona. Tutto viene elaborato nel tuo browser e nulla viene inviato a server.',
  welcomeRepo='Codice aperto su GitHub', moreLink='Altre estensioni · Sostieni il progetto ♥', moreUrl=EXT_EN,
  reviewTitle='Ti è utile?', reviewText='Una valutazione sul Chrome Web Store aiuta altre persone a trovarla.',
  reviewButton='Valuta l’estensione', reviewLater='Non ora', reviewNever='Non mostrare più',
  donateTitle='Grazie per averla usata tutto questo tempo!',
  donateText='Questa estensione è gratuita e senza pubblicità. Se ti è stata utile, una donazione volontaria aiuta a mantenerla e a creare nuovi strumenti.',
  donateButton='Sostieni con una donazione', donateLater='Non ora')

L['pt_BR'] = dict(
  extName='IA → PDF · MD · IA', extShortName='IA → PDF · MD · IA',
  extDescription='Salve seus chats do ChatGPT, Claude ou Gemini em PDF ou Markdown, com código e imagens, ou passe para outra IA e continue.',
  actionTitle='Imprimir esta conversa (Alt+Shift+P)', badgeError='Não é possível imprimir esta página',
  printTitle='Visualização de impressão', printButton='Imprimir / Salvar PDF',
  optPrompts='Mostrar minhas mensagens', optLabels='Mostrar quem fala', optCompact='Compacto', optDark='Tema escuro na tela',
  optCredit='Crédito no rodapé', optFont='Tamanho', fontSmall='Pequeno', fontNormal='Normal', fontLarge='Grande',
  roleUser='Você', roleAssistant='IA', roleContent='Conteúdo', messagesCount='$COUNT$ mensagens',
  modeSelection='Texto selecionado', modePage='Conteúdo da página (site não reconhecido)',
  notFound='Conversa não encontrada. Clique novamente no ícone da extensão na aba do chat.',
  printHint='Na janela de impressão, escolha “Salvar como PDF” como destino.', source='Fonte', creditText='Feito com',
  welcomeKicker='Instalação concluída',
  welcomeLead='Salve em PDF ou imprima suas conversas com qualquer IA em uma visão limpa, sem menus nem botões. Veja como, em três passos:',
  artExtensions='Extensões',
  step1Title='Fixe a extensão na barra',
  step1Text='Clique no ícone de <strong>peça de quebra-cabeça</strong> no canto superior direito do Chrome e depois no <strong>alfinete</strong> ao lado de “IA → PDF · MD · IA”. Assim o ícone fica sempre visível.',
  step2Title='Abra o chat e clique no ícone',
  step2Text='Abra no site da IA a conversa que deseja salvar e clique no ícone da extensão. Ela percorre o chat inteiro, mesmo os longos.',
  step3Title='Salve o PDF',
  step3Text='Abre-se uma aba com a visão limpa. Ajuste o que quiser (título, tamanho, mostrar ou ocultar suas mensagens) e clique em <strong>Imprimir / Salvar PDF</strong>. No destino, escolha “Salvar como PDF”.',
  tipsTitle='Dicas',
  tipShortcut='Atalho de teclado: <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (no Mac, <kbd>Option</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>).',
  tipSelection='Se você selecionar um trecho antes de clicar no ícone, só esse trecho será impresso.',
  tipOther='Em sites que não são chats de IA, imprime o conteúdo principal da página.',
  welcomePrivacy='A extensão só lê a aba quando você clica no ícone. Tudo é processado no seu navegador e nada é enviado a nenhum servidor.',
  welcomeRepo='Código aberto no GitHub', moreLink='Mais extensões · Apoie o projeto ♥', moreUrl=EXT_EN,
  reviewTitle='Está sendo útil?', reviewText='Uma avaliação na Chrome Web Store ajuda outras pessoas a encontrá-la.',
  reviewButton='Avaliar a extensão', reviewLater='Agora não', reviewNever='Não mostrar de novo',
  donateTitle='Obrigado por usá-la todo esse tempo!',
  donateText='Esta extensão é gratuita e sem anúncios. Se ela foi útil, uma doação voluntária ajuda a mantê-la e a criar novas ferramentas.',
  donateButton='Apoiar com uma doação', donateLater='Agora não')

L['pt_PT'] = dict(L['pt_BR'],
  extDescription='Guarde os seus chats do ChatGPT, Claude ou Gemini em PDF ou Markdown, com código e imagens, ou passe-os para outra IA.',
  actionTitle='Imprimir esta conversa (Alt+Shift+P)', printTitle='Pré-visualização de impressão', printButton='Imprimir / Guardar PDF',
  optPrompts='Mostrar as minhas mensagens', optDark='Tema escuro no ecrã', optCredit='Crédito no rodapé',
  roleUser='Você', notFound='Conversa não encontrada. Clique novamente no ícone da extensão no separador do chat.',
  printHint='Na janela de impressão, escolha «Guardar como PDF» como destino.', creditText='Feito com',
  welcomeLead='Guarde em PDF ou imprima as suas conversas com qualquer IA numa vista limpa, sem menus nem botões. Veja como, em três passos:',
  step1Title='Afixe a extensão na barra',
  step1Text='Clique no ícone da <strong>peça de puzzle</strong> no canto superior direito do Chrome e depois no <strong>pionés</strong> junto a «IA → PDF · MD · IA». Assim o ícone fica sempre visível.',
  step2Text='Abra no site da IA a conversa que quer guardar e clique no ícone da extensão. Percorre o chat inteiro, mesmo os longos.',
  step3Title='Guarde o PDF',
  step3Text='Abre-se um separador com a vista limpa. Ajuste o que quiser (título, tamanho, mostrar ou ocultar as suas mensagens) e clique em <strong>Imprimir / Guardar PDF</strong>. No destino, escolha «Guardar como PDF».',
  tipSelection='Se selecionar um excerto antes de clicar no ícone, só esse excerto é impresso.',
  welcomePrivacy='A extensão só lê o separador quando clica no ícone. Tudo é processado no seu navegador e nada é enviado para nenhum servidor.',
  reviewTitle='Está a ser útil?', reviewText='Uma avaliação na Chrome Web Store ajuda outras pessoas a encontrá-la.',
  reviewNever='Não voltar a mostrar',
  donateTitle='Obrigado por a usar todo este tempo!',
  donateText='Esta extensão é gratuita e sem anúncios. Se lhe foi útil, um donativo voluntário ajuda a mantê-la e a criar novas ferramentas.',
  donateButton='Apoiar com um donativo')

L['nl'] = dict(
  extName='AI → PDF · MD · AI', extShortName='AI → PDF · MD · AI',
  extDescription='Sla chats uit ChatGPT, Claude of Gemini op als pdf of Markdown, met code en afbeeldingen, of geef ze door aan een andere AI.',
  actionTitle='Dit gesprek afdrukken (Alt+Shift+P)', badgeError='Deze pagina kan niet worden afgedrukt',
  printTitle='Afdrukvoorbeeld', printButton='Afdrukken / Pdf opslaan',
  optPrompts='Mijn berichten tonen', optLabels='Tonen wie spreekt', optCompact='Compact', optDark='Donker thema op scherm',
  optCredit='Vermelding in voettekst', optFont='Grootte', fontSmall='Klein', fontNormal='Normaal', fontLarge='Groot',
  roleUser='Jij', roleAssistant='AI', roleContent='Inhoud', messagesCount='$COUNT$ berichten',
  modeSelection='Geselecteerde tekst', modePage='Pagina-inhoud (site niet herkend)',
  notFound='Gesprek niet gevonden. Klik nogmaals op het extensiepictogram in het chattabblad.',
  printHint='Kies in het afdrukvenster ‘Opslaan als pdf’ als bestemming.', source='Bron', creditText='Gemaakt met',
  welcomeKicker='Klaar voor gebruik',
  welcomeLead='Sla je gesprekken met elke AI op als pdf of druk ze af, in een strak overzicht zonder menu’s of knoppen. Zo werkt het, in drie stappen:',
  artExtensions='Extensies',
  step1Title='Zet de extensie vast in de balk',
  step1Text='Klik rechtsboven in Chrome op het <strong>puzzelstukje</strong> en daarna op de <strong>punaise</strong> naast ‘AI → PDF · MD · AI’. Dan blijft het pictogram altijd zichtbaar.',
  step2Title='Open de chat en klik op het pictogram',
  step2Text='Open op de website van de AI het gesprek dat je wilt bewaren en klik op het pictogram. De hele chat wordt doorlopen, ook lange.',
  step3Title='Sla de pdf op',
  step3Text='Er opent een tabblad met het strakke overzicht. Pas aan wat je wilt (titel, grootte, je berichten tonen of verbergen) en klik op <strong>Afdrukken / Pdf opslaan</strong>. Kies als bestemming ‘Opslaan als pdf’.',
  tipsTitle='Tips',
  tipShortcut='Sneltoets: <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (op de Mac <kbd>Option</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>).',
  tipSelection='Selecteer je tekst voordat je op het pictogram klikt, dan wordt alleen dat deel afgedrukt.',
  tipOther='Op websites die geen AI-chats zijn, wordt de hoofdinhoud van de pagina afgedrukt.',
  welcomePrivacy='De extensie leest het tabblad alleen als je op het pictogram klikt. Alles wordt in je browser verwerkt en er wordt niets naar een server gestuurd.',
  welcomeRepo='Open source op GitHub', moreLink='Meer extensies · Steun het project ♥', moreUrl=EXT_EN,
  reviewTitle='Heb je er iets aan?', reviewText='Een beoordeling in de Chrome Web Store helpt anderen haar te vinden.',
  reviewButton='Extensie beoordelen', reviewLater='Niet nu', reviewNever='Niet meer tonen',
  donateTitle='Bedankt dat je haar al zo lang gebruikt!',
  donateText='Deze extensie is gratis en zonder advertenties. Heb je er iets aan gehad, dan helpt een vrijwillige donatie om haar te onderhouden en nieuwe tools te maken.',
  donateButton='Steunen met een donatie', donateLater='Niet nu')

L['pl'] = dict(
  extName='AI → PDF · MD · AI', extShortName='AI → PDF · MD · AI',
  extDescription='Zapisuj czaty z ChatGPT, Claude lub Gemini do PDF albo Markdown, z kodem i obrazami, lub przekaż je innej AI, by kontynuować.',
  actionTitle='Drukuj tę rozmowę (Alt+Shift+P)', badgeError='Nie można wydrukować tej strony',
  printTitle='Podgląd wydruku', printButton='Drukuj / Zapisz PDF',
  optPrompts='Pokaż moje wiadomości', optLabels='Pokaż, kto mówi', optCompact='Kompaktowo', optDark='Ciemny motyw na ekranie',
  optCredit='Informacja w stopce', optFont='Rozmiar', fontSmall='Mały', fontNormal='Normalny', fontLarge='Duży',
  roleUser='Ty', roleAssistant='AI', roleContent='Treść', messagesCount='Wiadomości: $COUNT$',
  modeSelection='Zaznaczony tekst', modePage='Treść strony (nierozpoznana witryna)',
  notFound='Nie znaleziono rozmowy. Kliknij ponownie ikonę rozszerzenia na karcie czatu.',
  printHint='W oknie drukowania wybierz „Zapisz jako PDF” jako miejsce docelowe.', source='Źródło', creditText='Utworzono za pomocą',
  welcomeKicker='Zainstalowano',
  welcomeLead='Zapisuj do PDF lub drukuj rozmowy z dowolną AI w przejrzystym widoku, bez menu i przycisków. Oto jak, w trzech krokach:',
  artExtensions='Rozszerzenia',
  step1Title='Przypnij rozszerzenie do paska',
  step1Text='Kliknij ikonę <strong>puzzla</strong> w prawym górnym rogu Chrome, a potem <strong>pinezkę</strong> obok „AI → PDF · MD · AI”. Ikona będzie zawsze widoczna.',
  step2Title='Otwórz czat i kliknij ikonę',
  step2Text='Otwórz na stronie AI rozmowę, którą chcesz zapisać, i kliknij ikonę rozszerzenia. Przejdzie przez cały czat, także długi.',
  step3Title='Zapisz PDF',
  step3Text='Otworzy się karta z przejrzystym widokiem. Dostosuj, co chcesz (tytuł, rozmiar, pokaż lub ukryj swoje wiadomości), i kliknij <strong>Drukuj / Zapisz PDF</strong>. Jako miejsce docelowe wybierz „Zapisz jako PDF”.',
  tipsTitle='Wskazówki',
  tipShortcut='Skrót klawiszowy: <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (na Macu <kbd>Option</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>).',
  tipSelection='Jeśli zaznaczysz fragment tekstu przed kliknięciem ikony, wydrukowany zostanie tylko ten fragment.',
  tipOther='Na stronach, które nie są czatami AI, drukuje główną treść strony.',
  welcomePrivacy='Rozszerzenie odczytuje kartę tylko po kliknięciu ikony. Wszystko jest przetwarzane w przeglądarce i nic nie jest wysyłane na serwer.',
  welcomeRepo='Otwarty kod na GitHubie', moreLink='Więcej rozszerzeń · Wesprzyj projekt ♥', moreUrl=EXT_EN,
  reviewTitle='Przydaje się?', reviewText='Ocena w Chrome Web Store pomaga innym je znaleźć.',
  reviewButton='Oceń rozszerzenie', reviewLater='Nie teraz', reviewNever='Nie pokazuj więcej',
  donateTitle='Dziękujemy, że korzystasz z niego tak długo!',
  donateText='To rozszerzenie jest darmowe i bez reklam. Jeśli Ci się przydało, dobrowolna darowizna pomaga je utrzymać i tworzyć nowe narzędzia.',
  donateButton='Wesprzyj darowizną', donateLater='Nie teraz')

L['tr'] = dict(
  extName='YZ → PDF · MD · YZ', extShortName='YZ → PDF · MD · YZ',
  extDescription='ChatGPT, Claude veya Gemini sohbetlerini kod ve görsellerle PDF ya da Markdown olarak kaydedin veya başka bir yapay zekâya aktarın.',
  actionTitle='Bu sohbeti yazdır (Alt+Shift+P)', badgeError='Bu sayfa yazdırılamıyor',
  printTitle='Baskı önizleme', printButton='Yazdır / PDF kaydet',
  optPrompts='Mesajlarımı göster', optLabels='Kimin konuştuğunu göster', optCompact='Sıkı', optDark='Ekranda koyu tema',
  optCredit='Altbilgide kaynak', optFont='Boyut', fontSmall='Küçük', fontNormal='Normal', fontLarge='Büyük',
  roleUser='Siz', roleAssistant='YZ', roleContent='İçerik', messagesCount='$COUNT$ mesaj',
  modeSelection='Seçili metin', modePage='Sayfa içeriği (site tanınmadı)',
  notFound='Sohbet bulunamadı. Sohbet sekmesinde uzantı simgesine tekrar tıklayın.',
  printHint='Yazdırma penceresinde hedef olarak “PDF olarak kaydet”i seçin.', source='Kaynak', creditText='Şununla oluşturuldu:',
  welcomeKicker='Kurulum tamamlandı',
  welcomeLead='Herhangi bir yapay zekâyla yaptığınız sohbetleri menü ve düğme olmadan, temiz bir görünümde PDF olarak kaydedin veya yazdırın. Üç adımda şöyle:',
  artExtensions='Uzantılar',
  step1Title='Uzantıyı araç çubuğuna sabitleyin',
  step1Text='Chrome’un sağ üstündeki <strong>yapboz parçası</strong> simgesine, ardından “YZ → PDF · MD · YZ” yanındaki <strong>raptiyeye</strong> tıklayın. Simge her zaman görünür kalır.',
  step2Title='Sohbeti açın ve simgeye tıklayın',
  step2Text='Kaydetmek istediğiniz sohbeti yapay zekânın sitesinde açın ve uzantı simgesine tıklayın. Uzun olsa bile tüm sohbeti dolaşır.',
  step3Title='PDF’yi kaydedin',
  step3Text='Temiz görünümle yeni bir sekme açılır. İstediğinizi ayarlayın (başlık, boyut, mesajlarınızı gösterme veya gizleme) ve <strong>Yazdır / PDF kaydet</strong>’e tıklayın. Hedef olarak “PDF olarak kaydet”i seçin.',
  tipsTitle='İpuçları',
  tipShortcut='Klavye kısayolu: <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (Mac’te <kbd>Option</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>).',
  tipSelection='Simgeye tıklamadan önce bir metin seçerseniz yalnızca o kısım yazdırılır.',
  tipOther='Yapay zekâ sohbeti olmayan sitelerde sayfanın ana içeriğini yazdırır.',
  welcomePrivacy='Uzantı sekmeyi yalnızca simgeye tıkladığınızda okur. Her şey tarayıcınızda işlenir, hiçbir şey sunucuya gönderilmez.',
  welcomeRepo='GitHub’da açık kaynak', moreLink='Diğer uzantılar · Projeye destek olun ♥', moreUrl=EXT_EN,
  reviewTitle='İşinize yarıyor mu?', reviewText='Chrome Web Store’da bir değerlendirme, başkalarının onu bulmasına yardımcı olur.',
  reviewButton='Uzantıyı değerlendir', reviewLater='Şimdi değil', reviewNever='Bir daha gösterme',
  donateTitle='Bunca zamandır kullandığınız için teşekkürler!',
  donateText='Bu uzantı ücretsiz ve reklamsızdır. İşinize yaradıysa, gönüllü bir bağış onu sürdürmeye ve yeni araçlar yapmaya yardımcı olur.',
  donateButton='Bağışla destek ol', donateLater='Şimdi değil')

L['ru'] = dict(
  extName='ИИ → PDF · MD · ИИ', extShortName='ИИ → PDF · MD · ИИ',
  extDescription='Сохраняйте чаты ChatGPT, Claude или Gemini в PDF или Markdown с кодом и изображениями или передайте их другому ИИ.',
  actionTitle='Распечатать этот диалог (Alt+Shift+P)', badgeError='Эту страницу нельзя распечатать',
  printTitle='Предпросмотр печати', printButton='Печать / Сохранить PDF',
  optPrompts='Показывать мои сообщения', optLabels='Показывать, кто говорит', optCompact='Компактно', optDark='Тёмная тема на экране',
  optCredit='Подпись в нижнем колонтитуле', optFont='Размер', fontSmall='Мелкий', fontNormal='Обычный', fontLarge='Крупный',
  roleUser='Вы', roleAssistant='ИИ', roleContent='Содержимое', messagesCount='Сообщений: $COUNT$',
  modeSelection='Выделенный текст', modePage='Содержимое страницы (сайт не распознан)',
  notFound='Диалог не найден. Нажмите значок расширения ещё раз на вкладке с чатом.',
  printHint='В окне печати выберите «Сохранить как PDF» в качестве принтера.', source='Источник', creditText='Сделано с помощью',
  welcomeKicker='Установлено',
  welcomeLead='Сохраняйте в PDF или печатайте диалоги с любым ИИ в чистом виде, без меню и кнопок. Вот как, в три шага:',
  artExtensions='Расширения',
  step1Title='Закрепите расширение на панели',
  step1Text='Нажмите значок <strong>пазла</strong> в правом верхнем углу Chrome, затем <strong>булавку</strong> рядом с «ИИ → PDF · MD · ИИ». Значок всегда будет на виду.',
  step2Title='Откройте чат и нажмите значок',
  step2Text='Откройте на сайте ИИ диалог, который хотите сохранить, и нажмите значок расширения. Оно пройдёт весь чат, даже длинный.',
  step3Title='Сохраните PDF',
  step3Text='Откроется вкладка с чистым видом. Настройте, что нужно (заголовок, размер, показать или скрыть свои сообщения), и нажмите <strong>Печать / Сохранить PDF</strong>. В качестве принтера выберите «Сохранить как PDF».',
  tipsTitle='Советы',
  tipShortcut='Сочетание клавиш: <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (на Mac — <kbd>Option</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>).',
  tipSelection='Если перед нажатием значка выделить фрагмент текста, будет напечатан только он.',
  tipOther='На сайтах, которые не являются чатами с ИИ, печатается основное содержимое страницы.',
  welcomePrivacy='Расширение читает вкладку, только когда вы нажимаете значок. Всё обрабатывается в браузере, ничего не отправляется на серверы.',
  welcomeRepo='Открытый код на GitHub', moreLink='Другие расширения · Поддержать проект ♥', moreUrl=EXT_EN,
  reviewTitle='Расширение вам полезно?', reviewText='Оценка в Chrome Web Store помогает другим его найти.',
  reviewButton='Оценить расширение', reviewLater='Не сейчас', reviewNever='Больше не показывать',
  donateTitle='Спасибо, что пользуетесь им всё это время!',
  donateText='Это расширение бесплатное и без рекламы. Если оно вам помогло, добровольное пожертвование поможет его поддерживать и создавать новые инструменты.',
  donateButton='Поддержать пожертвованием', donateLater='Не сейчас')

L['ja'] = dict(
  extName='AI → PDF · MD · AI', extShortName='AI → PDF · MD · AI',
  extDescription='ChatGPT、Claude、Gemini のチャットを、コードや画像ごと PDF・Markdown に保存。別の AI に渡して続きも。',
  actionTitle='この会話を印刷（Alt+Shift+P）', badgeError='このページは印刷できません',
  printTitle='印刷プレビュー', printButton='印刷 / PDF 保存',
  optPrompts='自分のメッセージを表示', optLabels='発言者を表示', optCompact='コンパクト', optDark='画面ではダークテーマ',
  optCredit='フッターにクレジット', optFont='サイズ', fontSmall='小', fontNormal='標準', fontLarge='大',
  roleUser='あなた', roleAssistant='AI', roleContent='コンテンツ', messagesCount='$COUNT$ 件のメッセージ',
  modeSelection='選択したテキスト', modePage='ページの内容（未対応のサイト）',
  notFound='会話が見つかりません。チャットのタブで拡張機能のアイコンをもう一度クリックしてください。',
  printHint='印刷ダイアログで送信先に「PDF に保存」を選んでください。', source='出典', creditText='作成ツール:',
  welcomeKicker='インストール完了',
  welcomeLead='あらゆる AI との会話を、メニューやボタンのないすっきりした表示で PDF に保存・印刷できます。使い方は 3 ステップ:',
  artExtensions='拡張機能',
  step1Title='拡張機能をツールバーに固定',
  step1Text='Chrome 右上の<strong>パズルのピース</strong>のアイコンをクリックし、「AI → PDF · MD · AI」の横の<strong>ピン</strong>をクリックします。これでアイコンが常に表示されます。',
  step2Title='チャットを開いてアイコンをクリック',
  step2Text='保存したい会話を AI のサイトで開き、拡張機能のアイコンをクリックします。長い会話でも全体を読み込みます。',
  step3Title='PDF を保存',
  step3Text='すっきりした表示のタブが開きます。タイトルやサイズ、自分のメッセージの表示などを調整して、<strong>印刷 / PDF 保存</strong>をクリック。送信先で「PDF に保存」を選びます。',
  tipsTitle='ヒント',
  tipShortcut='キーボードショートカット: <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>（Mac は <kbd>Option</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>）。',
  tipSelection='アイコンをクリックする前にテキストを選択すると、その部分だけが印刷されます。',
  tipOther='AI チャット以外のサイトでは、ページのメインコンテンツを印刷します。',
  welcomePrivacy='拡張機能がタブを読み込むのは、アイコンをクリックしたときだけです。処理はすべてブラウザ内で行われ、サーバーには何も送信されません。',
  welcomeRepo='GitHub でオープンソース', moreLink='ほかの拡張機能 · プロジェクトを応援 ♥', moreUrl=EXT_EN,
  reviewTitle='お役に立っていますか？', reviewText='Chrome ウェブストアで評価していただくと、ほかの人が見つけやすくなります。',
  reviewButton='拡張機能を評価', reviewLater='今はしない', reviewNever='今後表示しない',
  donateTitle='長くご利用いただきありがとうございます！',
  donateText='この拡張機能は無料・広告なしです。お役に立ったなら、任意のご寄付が保守と新しいツールづくりの支えになります。',
  donateButton='寄付で応援する', donateLater='今はしない')

L['ko'] = dict(
  extName='AI → PDF · MD · AI', extShortName='AI → PDF · MD · AI',
  extDescription='ChatGPT, Claude, Gemini 채팅을 코드와 이미지까지 PDF나 Markdown으로 저장하거나 다른 AI로 넘겨 이어 가세요.',
  actionTitle='이 대화 인쇄(Alt+Shift+P)', badgeError='이 페이지는 인쇄할 수 없습니다',
  printTitle='인쇄 미리보기', printButton='인쇄 / PDF 저장',
  optPrompts='내 메시지 표시', optLabels='화자 표시', optCompact='간결하게', optDark='화면에서 어두운 테마',
  optCredit='바닥글에 출처 표시', optFont='크기', fontSmall='작게', fontNormal='보통', fontLarge='크게',
  roleUser='나', roleAssistant='AI', roleContent='내용', messagesCount='메시지 $COUNT$개',
  modeSelection='선택한 텍스트', modePage='페이지 내용(인식되지 않은 사이트)',
  notFound='대화를 찾을 수 없습니다. 채팅 탭에서 확장 프로그램 아이콘을 다시 클릭하세요.',
  printHint='인쇄 대화상자에서 대상으로 ‘PDF로 저장’을 선택하세요.', source='출처', creditText='제작 도구:',
  welcomeKicker='설치 완료',
  welcomeLead='어떤 AI와의 대화든 메뉴나 버튼 없이 깔끔한 화면으로 PDF로 저장하거나 인쇄하세요. 사용법은 세 단계입니다:',
  artExtensions='확장 프로그램',
  step1Title='확장 프로그램을 툴바에 고정',
  step1Text='Chrome 오른쪽 위의 <strong>퍼즐 조각</strong> 아이콘을 클릭한 다음 ‘AI → PDF · MD · AI’ 옆의 <strong>고정핀</strong>을 클릭하세요. 아이콘이 항상 표시됩니다.',
  step2Title='채팅을 열고 아이콘 클릭',
  step2Text='저장하려는 대화를 AI 사이트에서 열고 확장 프로그램 아이콘을 클릭하세요. 긴 대화도 전체를 불러옵니다.',
  step3Title='PDF 저장',
  step3Text='깔끔한 화면의 탭이 열립니다. 제목, 크기, 내 메시지 표시 여부 등을 조정하고 <strong>인쇄 / PDF 저장</strong>을 클릭하세요. 대상에서 ‘PDF로 저장’을 선택합니다.',
  tipsTitle='팁',
  tipShortcut='단축키: <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (Mac에서는 <kbd>Option</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>).',
  tipSelection='아이콘을 클릭하기 전에 텍스트를 선택하면 그 부분만 인쇄됩니다.',
  tipOther='AI 채팅이 아닌 사이트에서는 페이지의 주요 내용을 인쇄합니다.',
  welcomePrivacy='확장 프로그램은 아이콘을 클릭할 때만 탭을 읽습니다. 모든 처리는 브라우저에서 이루어지며 어떤 서버로도 전송되지 않습니다.',
  welcomeRepo='GitHub 오픈 소스', moreLink='다른 확장 프로그램 · 프로젝트 후원 ♥', moreUrl=EXT_EN,
  reviewTitle='도움이 되고 있나요?', reviewText='Chrome 웹 스토어에 평가를 남기면 다른 사람들이 찾는 데 도움이 됩니다.',
  reviewButton='확장 프로그램 평가', reviewLater='나중에', reviewNever='다시 표시 안 함',
  donateTitle='오랫동안 사용해 주셔서 감사합니다!',
  donateText='이 확장 프로그램은 무료이며 광고가 없습니다. 도움이 되셨다면 자발적인 후원이 유지 관리와 새로운 도구 제작에 힘이 됩니다.',
  donateButton='후원하기', donateLater='나중에')

L['zh_CN'] = dict(
  extName='AI → PDF · MD · AI', extShortName='AI → PDF · MD · AI',
  extDescription='将 ChatGPT、Claude 或 Gemini 的聊天连同代码和图片保存为 PDF 或 Markdown，或交给另一个 AI 继续。',
  actionTitle='打印此对话（Alt+Shift+P）', badgeError='无法打印此页面',
  printTitle='打印预览', printButton='打印 / 保存 PDF',
  optPrompts='显示我的消息', optLabels='显示发言者', optCompact='紧凑', optDark='屏幕深色主题',
  optCredit='页脚署名', optFont='字号', fontSmall='小', fontNormal='标准', fontLarge='大',
  roleUser='你', roleAssistant='AI', roleContent='内容', messagesCount='$COUNT$ 条消息',
  modeSelection='所选文本', modePage='页面内容（未识别的网站）',
  notFound='未找到对话。请在聊天标签页中再次点击扩展程序图标。',
  printHint='在打印对话框中，将目标打印机设为“另存为 PDF”。', source='来源', creditText='制作工具：',
  welcomeKicker='安装完成',
  welcomeLead='将你与任何 AI 的对话以简洁视图保存为 PDF 或打印，没有菜单和按钮。只需三步：',
  artExtensions='扩展程序',
  step1Title='将扩展程序固定到工具栏',
  step1Text='点击 Chrome 右上角的<strong>拼图</strong>图标，再点击“AI → PDF · MD · AI”旁边的<strong>图钉</strong>。图标就会一直显示。',
  step2Title='打开聊天并点击图标',
  step2Text='在 AI 网站上打开要保存的对话，然后点击扩展程序图标。即使对话很长，也会完整读取。',
  step3Title='保存 PDF',
  step3Text='会打开一个显示简洁视图的标签页。按需调整（标题、字号、显示或隐藏你的消息），然后点击<strong>打印 / 保存 PDF</strong>。目标打印机选择“另存为 PDF”。',
  tipsTitle='小提示',
  tipShortcut='快捷键：<kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>（Mac 上为 <kbd>Option</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>）。',
  tipSelection='如果在点击图标前选中一段文字，则只打印这部分。',
  tipOther='在非 AI 聊天的网站上，会打印页面的主要内容。',
  welcomePrivacy='只有在你点击图标时，扩展程序才会读取标签页。所有处理都在浏览器中完成，不会向任何服务器发送数据。',
  welcomeRepo='GitHub 开源代码', moreLink='更多扩展程序 · 支持本项目 ♥', moreUrl=EXT_EN,
  reviewTitle='觉得有用吗？', reviewText='在 Chrome 应用商店给出评分，可以帮助更多人找到它。',
  reviewButton='为扩展程序评分', reviewLater='以后再说', reviewNever='不再显示',
  donateTitle='感谢你一直以来的使用！',
  donateText='本扩展程序免费且无广告。如果它对你有帮助，自愿捐助可以支持维护并开发新工具。',
  donateButton='捐助支持', donateLater='以后再说')

L['zh_TW'] = dict(
  extName='AI → PDF · MD · AI', extShortName='AI → PDF · MD · AI',
  extDescription='將 ChatGPT、Claude 或 Gemini 的聊天連同程式碼和圖片儲存為 PDF 或 Markdown，或交給另一個 AI 繼續。',
  actionTitle='列印這段對話（Alt+Shift+P）', badgeError='無法列印此頁面',
  printTitle='預覽列印', printButton='列印 / 儲存 PDF',
  optPrompts='顯示我的訊息', optLabels='顯示發言者', optCompact='緊湊', optDark='螢幕深色主題',
  optCredit='頁尾署名', optFont='字級', fontSmall='小', fontNormal='標準', fontLarge='大',
  roleUser='你', roleAssistant='AI', roleContent='內容', messagesCount='$COUNT$ 則訊息',
  modeSelection='所選文字', modePage='頁面內容（未辨識的網站）',
  notFound='找不到對話。請在聊天分頁中再次點選擴充功能圖示。',
  printHint='在列印對話框中，將目的地設為「另存為 PDF」。', source='來源', creditText='製作工具：',
  welcomeKicker='安裝完成',
  welcomeLead='將你與任何 AI 的對話以簡潔檢視儲存為 PDF 或列印，沒有選單和按鈕。只要三個步驟：',
  artExtensions='擴充功能',
  step1Title='將擴充功能固定到工具列',
  step1Text='點選 Chrome 右上角的<strong>拼圖</strong>圖示，再點選「AI → PDF · MD · AI」旁的<strong>圖釘</strong>。圖示就會一直顯示。',
  step2Title='開啟聊天並點選圖示',
  step2Text='在 AI 網站上開啟要儲存的對話，然後點選擴充功能圖示。即使對話很長，也會完整讀取。',
  step3Title='儲存 PDF',
  step3Text='會開啟一個顯示簡潔檢視的分頁。依需要調整（標題、字級、顯示或隱藏你的訊息），然後點選<strong>列印 / 儲存 PDF</strong>。目的地選擇「另存為 PDF」。',
  tipsTitle='小技巧',
  tipShortcut='快速鍵：<kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>（Mac 上為 <kbd>Option</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>）。',
  tipSelection='如果在點選圖示前選取一段文字，就只會列印這部分。',
  tipOther='在非 AI 聊天的網站上，會列印頁面的主要內容。',
  welcomePrivacy='只有在你點選圖示時，擴充功能才會讀取分頁。所有處理都在瀏覽器中完成，不會傳送任何資料到伺服器。',
  welcomeRepo='GitHub 開放原始碼', moreLink='更多擴充功能 · 支持這個專案 ♥', moreUrl=EXT_EN,
  reviewTitle='覺得實用嗎？', reviewText='在 Chrome 線上應用程式商店給予評分，可以幫助更多人找到它。',
  reviewButton='為擴充功能評分', reviewLater='稍後再說', reviewNever='不再顯示',
  donateTitle='感謝你一直以來的使用！',
  donateText='這個擴充功能免費且沒有廣告。如果它對你有幫助，自願捐款可以支持維護並開發新工具。',
  donateButton='捐款支持', donateLater='稍後再說')

# Artefactos de Claude: aviso y botón de la vista de impresión
ARTIFACT = {
  'es': ('Hay un artefacto de Claude abierto. Para incluirlo, permite que la extensión lea los artefactos de Claude (solo se pide una vez).', 'Incluir el artefacto'),
  'en': ('A Claude artifact is open. To include it, allow the extension to read Claude artifacts (you only need to do this once).', 'Include the artifact'),
  'fr': ('Un artefact de Claude est ouvert. Pour l’inclure, autorisez l’extension à lire les artefacts de Claude (une seule fois).', 'Inclure l’artefact'),
  'de': ('Ein Claude-Artefakt ist geöffnet. Um es einzubeziehen, erlauben Sie der Erweiterung, Claude-Artefakte zu lesen (nur einmal nötig).', 'Artefakt einbeziehen'),
  'it': ('C’è un artefatto di Claude aperto. Per includerlo, consenti all’estensione di leggere gli artefatti di Claude (basta una volta).', 'Includi l’artefatto'),
  'pt_BR': ('Há um artefato do Claude aberto. Para incluí-lo, permita que a extensão leia os artefatos do Claude (só é pedido uma vez).', 'Incluir o artefato'),
  'pt_PT': ('Há um artefacto do Claude aberto. Para o incluir, permita que a extensão leia os artefactos do Claude (só é pedido uma vez).', 'Incluir o artefacto'),
  'nl': ('Er is een Claude-artefact geopend. Sta de extensie toe Claude-artefacten te lezen om het op te nemen (dit hoeft maar één keer).', 'Artefact opnemen'),
  'pl': ('Otwarty jest artefakt Claude. Aby go dołączyć, zezwól rozszerzeniu na odczyt artefaktów Claude (wystarczy raz).', 'Dołącz artefakt'),
  'tr': ('Açık bir Claude yapıtı var. Eklemek için uzantının Claude yapıtlarını okumasına izin verin (yalnızca bir kez istenir).', 'Yapıtı ekle'),
  'ru': ('Открыт артефакт Claude. Чтобы добавить его, разрешите расширению читать артефакты Claude (это нужно сделать один раз).', 'Добавить артефакт'),
  'ja': ('Claude のアーティファクトが開いています。含めるには、拡張機能に Claude のアーティファクトの読み取りを許可してください（初回のみ）。', 'アーティファクトを含める'),
  'ko': ('Claude 아티팩트가 열려 있습니다. 포함하려면 확장 프로그램이 Claude 아티팩트를 읽도록 허용하세요(한 번만 필요).', '아티팩트 포함'),
  'zh_CN': ('已打开一个 Claude 工件。如需包含它，请允许扩展程序读取 Claude 工件（只需一次）。', '包含工件'),
  'zh_TW': ('已開啟一個 Claude 成品。如要包含它，請允許擴充功能讀取 Claude 成品（只需一次）。', '包含成品'),
}
for _lang, (_ask, _btn) in ARTIFACT.items():
    L[_lang].update(artifactAsk=_ask, artifactButton=_btn)

# Exportación a Markdown: descargar, copiar, aviso de copiado y las notas que
# sustituyen a imágenes y diseños que no viajan en el texto
MARKDOWN = {
  'es': ('Descargar .md', 'Copiar Markdown', 'Copiado', '[imagen]', '[diseño]'),
  'en': ('Download .md', 'Copy Markdown', 'Copied', '[image]', '[design]'),
  'fr': ('Télécharger .md', 'Copier en Markdown', 'Copié', '[image]', '[maquette]'),
  'de': ('.md herunterladen', 'Markdown kopieren', 'Kopiert', '[Bild]', '[Design]'),
  'it': ('Scarica .md', 'Copia Markdown', 'Copiato', '[immagine]', '[design]'),
  'pt_BR': ('Baixar .md', 'Copiar Markdown', 'Copiado', '[imagem]', '[design]'),
  'pt_PT': ('Transferir .md', 'Copiar Markdown', 'Copiado', '[imagem]', '[design]'),
  'nl': ('.md downloaden', 'Markdown kopiëren', 'Gekopieerd', '[afbeelding]', '[ontwerp]'),
  'pl': ('Pobierz .md', 'Kopiuj Markdown', 'Skopiowano', '[obraz]', '[projekt]'),
  'tr': ('.md indir', 'Markdown kopyala', 'Kopyalandı', '[görsel]', '[tasarım]'),
  'ru': ('Скачать .md', 'Копировать Markdown', 'Скопировано', '[изображение]', '[макет]'),
  'ja': ('.md をダウンロード', 'Markdown をコピー', 'コピーしました', '[画像]', '[デザイン]'),
  'ko': ('.md 다운로드', 'Markdown 복사', '복사됨', '[이미지]', '[디자인]'),
  'zh_CN': ('下载 .md', '复制 Markdown', '已复制', '[图片]', '[设计]'),
  'zh_TW': ('下載 .md', '複製 Markdown', '已複製', '[圖片]', '[設計]'),
}
for _lang, _t in MARKDOWN.items():
    L[_lang].update(zip(['mdDownload', 'mdCopy', 'mdCopied', 'mdImage', 'mdDesign'], _t))

# .zip: el .md con las imágenes, los diseños y los artefactos como archivos (2.2.6)
ZIP = {
  'es': ('Descargar .zip', 'El .md con las imágenes, los diseños y los artefactos en archivos aparte'),
  'en': ('Download .zip', 'The .md with images, designs and artifacts as separate files'),
  'fr': ('Télécharger .zip', 'Le .md avec les images, maquettes et artefacts dans des fichiers séparés'),
  'de': ('.zip herunterladen', 'Die .md mit Bildern, Designs und Artefakten als eigene Dateien'),
  'it': ('Scarica .zip', 'Il .md con immagini, design e artefatti in file separati'),
  'pt_BR': ('Baixar .zip', 'O .md com imagens, designs e artefatos em arquivos separados'),
  'pt_PT': ('Transferir .zip', 'O .md com imagens, designs e artefactos em ficheiros separados'),
  'nl': ('.zip downloaden', 'De .md met afbeeldingen, ontwerpen en artefacten als losse bestanden'),
  'pl': ('Pobierz .zip', 'Plik .md z obrazami, projektami i artefaktami w osobnych plikach'),
  'tr': ('.zip indir', 'Görseller, tasarımlar ve Artifact’ler ayrı dosyalarda, .md ile birlikte'),
  'ru': ('Скачать .zip', 'Файл .md с изображениями, макетами и артефактами в отдельных файлах'),
  'ja': ('.zip をダウンロード', '.md と、画像・デザイン・アーティファクトを別ファイルで'),
  'ko': ('.zip 다운로드', '.md와 이미지, 디자인, 아티팩트를 별도 파일로'),
  'zh_CN': ('下载 .zip', '.md 以及单独保存的图片、设计和 Artifacts'),
  'zh_TW': ('下載 .zip', '.md 以及另存的圖片、設計和 Artifacts'),
}
for _lang, _t in ZIP.items():
    L[_lang].update(zip(['zipDownload', 'zipHint'], _t))

# Ramas del chat (al editar un mensaje o regenerar): opción y títulos (2.2.7)
BRANCHES = {
  'es': ('Otras ramas', 'Otras ramas del chat', 'Rama {n} (desde el mensaje {from})'),
  'en': ('Other branches', 'Other branches of the chat', 'Branch {n} (from message {from})'),
  'fr': ('Autres branches', 'Autres branches du chat', 'Branche {n} (à partir du message {from})'),
  'de': ('Andere Zweige', 'Andere Zweige des Chats', 'Zweig {n} (ab Nachricht {from})'),
  'it': ('Altri rami', 'Altri rami della chat', 'Ramo {n} (dal messaggio {from})'),
  'pt_BR': ('Outros ramos', 'Outros ramos do chat', 'Ramo {n} (a partir da mensagem {from})'),
  'pt_PT': ('Outros ramos', 'Outros ramos do chat', 'Ramo {n} (a partir da mensagem {from})'),
  'nl': ('Andere vertakkingen', 'Andere vertakkingen van de chat', 'Vertakking {n} (vanaf bericht {from})'),
  'pl': ('Inne gałęzie', 'Inne gałęzie czatu', 'Gałąź {n} (od wiadomości {from})'),
  'tr': ('Diğer dallar', 'Sohbetin diğer dalları', 'Dal {n} ({from}. mesajdan itibaren)'),
  'ru': ('Другие ветки', 'Другие ветки чата', 'Ветка {n} (с сообщения {from})'),
  'ja': ('ほかの分岐', 'チャットのほかの分岐', '分岐 {n}（メッセージ {from} から）'),
  'ko': ('다른 분기', '채팅의 다른 분기', '분기 {n} (메시지 {from}부터)'),
  'zh_CN': ('其他分支', '聊天的其他分支', '分支 {n}（从第 {from} 条消息开始）'),
  'zh_TW': ('其他分支', '聊天的其他分支', '分支 {n}（從第 {from} 則訊息開始）'),
}
for _lang, _t in BRANCHES.items():
    L[_lang].update(zip(['optBranches', 'branchesTitle', 'branchHead'], _t))

# Hilos de un proyecto de Claude Code (2.2.7)
THREADS = {
  'es': ('Hilos', 'Hilos del proyecto'), 'en': ('Threads', 'Project threads'),
  'fr': ('Fils', 'Fils du projet'), 'de': ('Threads', 'Threads des Projekts'),
  'it': ('Thread', 'Thread del progetto'), 'pt_BR': ('Threads', 'Threads do projeto'),
  'pt_PT': ('Threads', 'Threads do projeto'), 'nl': ('Threads', 'Threads van het project'),
  'pl': ('Wątki', 'Wątki projektu'), 'tr': ('Başlıklar', 'Projenin başlıkları'),
  'ru': ('Ветки обсуждения', 'Ветки обсуждения проекта'), 'ja': ('スレッド', 'プロジェクトのスレッド'),
  'ko': ('스레드', '프로젝트 스레드'), 'zh_CN': ('线程', '项目线程'), 'zh_TW': ('討論串', '專案討論串'),
}
for _lang, _t in THREADS.items():
    L[_lang].update(zip(['optThreads', 'threadsTitle'], _t))

# Desplegable de hilos y ramas (2.2.7)
PICK = {
  'es': ('Todos', 'Ninguno'), 'en': ('All', 'None'), 'fr': ('Tous', 'Aucun'), 'de': ('Alle', 'Keine'),
  'it': ('Tutti', 'Nessuno'), 'pt_BR': ('Todos', 'Nenhum'), 'pt_PT': ('Todos', 'Nenhum'), 'nl': ('Alle', 'Geen'),
  'pl': ('Wszystkie', 'Żadne'), 'tr': ('Tümü', 'Hiçbiri'), 'ru': ('Все', 'Ни одного'), 'ja': ('すべて', 'なし'),
  'ko': ('모두', '없음'), 'zh_CN': ('全部', '无'), 'zh_TW': ('全部', '無'),
}
for _lang, _t in PICK.items():
    L[_lang].update(zip(['pickAll', 'pickNone'], _t))

# Etiqueta «beta» en lo que aún está en pruebas (2.2.8)
BETA = {
  'es': ('beta', 'En pruebas: puede fallar en algunas webs. Si algo no sale bien, avísanos.'),
  'en': ('beta', 'In testing: it may not work on some sites. If something goes wrong, let us know.'),
  'fr': ('bêta', 'En test : peut ne pas fonctionner sur certains sites. Si quelque chose ne va pas, dites-le-nous.'),
  'de': ('Beta', 'In der Testphase: funktioniert evtl. nicht auf allen Websites. Sag uns Bescheid, wenn etwas nicht klappt.'),
  'it': ('beta', 'In prova: potrebbe non funzionare su alcuni siti. Se qualcosa non va, faccelo sapere.'),
  'pt_BR': ('beta', 'Em testes: pode falhar em alguns sites. Se algo der errado, avise a gente.'),
  'pt_PT': ('beta', 'Em testes: pode falhar em alguns sites. Se algo correr mal, avise-nos.'),
  'nl': ('bèta', 'In de testfase: werkt mogelijk niet op elke site. Laat het ons weten als er iets misgaat.'),
  'pl': ('beta', 'W fazie testów: na niektórych stronach może nie działać. Jeśli coś pójdzie nie tak, daj nam znać.'),
  'tr': ('beta', 'Test aşamasında: bazı sitelerde çalışmayabilir. Bir sorun olursa bize bildirin.'),
  'ru': ('бета', 'В тестировании: на некоторых сайтах может не работать. Если что-то не так, сообщите нам.'),
  'ja': ('ベータ', 'テスト中: 一部のサイトでは動作しない場合があります。うまくいかないときはお知らせください。'),
  'ko': ('베타', '테스트 중: 일부 사이트에서는 작동하지 않을 수 있습니다. 문제가 있으면 알려 주세요.'),
  'zh_CN': ('测试版', '测试中：在某些网站上可能无法正常工作。如有问题，请告诉我们。'),
  'zh_TW': ('測試版', '測試中：在某些網站上可能無法正常運作。如有問題，請告訴我們。'),
}
for _lang, _t in BETA.items():
    L[_lang].update(zip(['beta', 'betaHint'], _t))

# «Compártela» (2.2.9): botón, frase de la bienvenida, texto que se comparte ({name} = nombre de la extensión),
# copiar enlace, copiado, correo y «más opciones» (menú del sistema)
SHARE = {
  'es': ('Compártela', '¿Conoces a alguien a quien le vendría bien? Compártela, también es una forma de apoyar el proyecto.', 'Uso {name} para guardar mis chats con IA en PDF o Markdown y pasarlos a otra IA. Es gratis:', 'Copiar enlace', 'Enlace copiado ✓', 'Correo', 'Más opciones…'),
  'en': ('Share it', 'Know someone who would find it useful? Share it: that helps the project too.', 'I use {name} to save my AI chats as PDF or Markdown and pass them to another AI. It’s free:', 'Copy link', 'Link copied ✓', 'Email', 'More options…'),
  'fr': ('Partagez-la', 'Vous connaissez quelqu’un à qui elle serait utile ? Partagez-la : c’est aussi une façon de soutenir le projet.', 'J’utilise {name} pour enregistrer mes chats d’IA en PDF ou Markdown et les passer à une autre IA. C’est gratuit :', 'Copier le lien', 'Lien copié ✓', 'E-mail', 'Plus d’options…'),
  'de': ('Teilen', 'Kennen Sie jemanden, dem sie helfen würde? Teilen Sie sie – auch so unterstützen Sie das Projekt.', 'Ich speichere meine KI-Chats mit {name} als PDF oder Markdown und gebe sie an andere KIs weiter. Kostenlos:', 'Link kopieren', 'Link kopiert ✓', 'E-Mail', 'Weitere Optionen …'),
  'it': ('Condividila', 'Conosci qualcuno a cui potrebbe servire? Condividila: è anche un modo per sostenere il progetto.', 'Uso {name} per salvare le mie chat con l’IA in PDF o Markdown e passarle a un’altra IA. È gratis:', 'Copia link', 'Link copiato ✓', 'E-mail', 'Altre opzioni…'),
  'pt_BR': ('Compartilhe', 'Conhece alguém que acharia útil? Compartilhe: também é uma forma de apoiar o projeto.', 'Uso o {name} para salvar meus chats com IA em PDF ou Markdown e passá-los para outra IA. É grátis:', 'Copiar link', 'Link copiado ✓', 'E-mail', 'Mais opções…'),
  'pt_PT': ('Partilhe', 'Conhece alguém a quem daria jeito? Partilhe: também é uma forma de apoiar o projeto.', 'Uso o {name} para guardar os meus chats com IA em PDF ou Markdown e passá-los para outra IA. É grátis:', 'Copiar ligação', 'Ligação copiada ✓', 'E-mail', 'Mais opções…'),
  'nl': ('Delen', 'Ken je iemand die er iets aan heeft? Deel hem: zo steun je het project ook.', 'Ik gebruik {name} om mijn AI-chats op te slaan als pdf of Markdown en door te geven aan een andere AI. Gratis:', 'Link kopiëren', 'Link gekopieerd ✓', 'E-mail', 'Meer opties…'),
  'pl': ('Udostępnij', 'Znasz kogoś, komu by się przydała? Udostępnij ją – to też wsparcie dla projektu.', 'Używam {name}, by zapisywać czaty z AI do PDF lub Markdown i przekazywać je innej AI. Za darmo:', 'Kopiuj link', 'Skopiowano link ✓', 'E-mail', 'Więcej opcji…'),
  'tr': ('Paylaş', 'İşine yarayacak birini tanıyor musunuz? Paylaşın; bu da projeye destek olur.', 'Yapay zekâ sohbetlerimi PDF veya Markdown olarak kaydetmek ve başka bir yapay zekâya aktarmak için {name} kullanıyorum. Ücretsiz:', 'Bağlantıyı kopyala', 'Bağlantı kopyalandı ✓', 'E-posta', 'Diğer seçenekler…'),
  'ru': ('Поделиться', 'Знаете, кому это пригодится? Поделитесь — это тоже поддержка проекта.', 'Я сохраняю чаты с ИИ в PDF или Markdown и передаю их другому ИИ с помощью {name}. Бесплатно:', 'Копировать ссылку', 'Ссылка скопирована ✓', 'Почта', 'Другие варианты…'),
  'ja': ('シェアする', '役に立ちそうな人がいたら、ぜひシェアしてください。それもプロジェクトの応援になります。', '{name} で AI チャットを PDF や Markdown に保存したり、別の AI に渡したりしています。無料です：', 'リンクをコピー', 'リンクをコピーしました ✓', 'メール', 'その他…'),
  'ko': ('공유하기', '도움이 될 만한 사람이 있나요? 공유해 주세요. 그것도 프로젝트를 응원하는 방법입니다.', '{name}(으)로 AI 채팅을 PDF나 Markdown으로 저장하고 다른 AI로 넘기고 있어요. 무료예요:', '링크 복사', '링크 복사됨 ✓', '이메일', '더 보기…'),
  'zh_CN': ('分享', '认识用得上的人吗？分享给他们，这也是对项目的支持。', '我用 {name} 把 AI 聊天保存为 PDF 或 Markdown，还能交给另一个 AI。免费：', '复制链接', '链接已复制 ✓', '邮件', '更多选项…'),
  'zh_TW': ('分享', '認識用得上的人嗎？分享給他們，這也是對專案的支持。', '我用 {name} 把 AI 聊天儲存為 PDF 或 Markdown，還能交給另一個 AI。免費：', '複製連結', '已複製連結 ✓', '電子郵件', '更多選項…'),
}
for _lang, _t in SHARE.items():
    L[_lang].update(zip(['shareButton', 'shareLead', 'shareText', 'shareCopy', 'shareCopied', 'shareMail', 'shareMore'], _t))

# «Apoya el proyecto» (2.2.12): franja de la bienvenida y de las novedades, con el formato del aviso
# de valoración. Título, texto, Donar, Valórala (solo en novedades) e Ideas y código en GitHub
SUPPORT = {
  'es': ('¿Te gusta? Ayúdanos a que siga creciendo.', 'Es gratis, sin anuncios y de código abierto. Así puedes colaborar:', 'Donar', 'Valórala', 'Ideas y código en GitHub'),
  'en': ('Like it? Help it keep growing.', 'It’s free, ad-free and open source. Here’s how you can help:', 'Donate', 'Rate it', 'Ideas and code on GitHub'),
  'fr': ('Elle vous plaît ? Aidez-la à grandir.', 'Elle est gratuite, sans publicité et open source. Voici comment contribuer :', 'Faire un don', 'Notez-la', 'Idées et code sur GitHub'),
  'de': ('Gefällt sie Ihnen? Helfen Sie mit.', 'Sie ist kostenlos, werbefrei und Open Source. So können Sie beitragen:', 'Spenden', 'Bewerten', 'Ideen und Code auf GitHub'),
  'it': ('Ti piace? Aiutaci a farla crescere.', 'È gratuita, senza pubblicità e open source. Ecco come puoi contribuire:', 'Dona', 'Valutala', 'Idee e codice su GitHub'),
  'pt_BR': ('Gostou? Ajude a extensão a crescer.', 'É grátis, sem anúncios e de código aberto. Veja como colaborar:', 'Doar', 'Avalie', 'Ideias e código no GitHub'),
  'pt_PT': ('Gosta? Ajude a extensão a crescer.', 'É grátis, sem anúncios e de código aberto. Veja como colaborar:', 'Doar', 'Avalie', 'Ideias e código no GitHub'),
  'nl': ('Bevalt hij je? Help hem groeien.', 'Hij is gratis, zonder advertenties en open source. Zo kun je helpen:', 'Doneren', 'Beoordelen', 'Ideeën en code op GitHub'),
  'pl': ('Podoba ci się? Pomóż jej się rozwijać.', 'Jest darmowa, bez reklam i open source. Tak możesz pomóc:', 'Wesprzyj', 'Oceń', 'Pomysły i kod na GitHubie'),
  'tr': ('Beğendiniz mi? Büyümesine yardım edin.', 'Ücretsiz, reklamsız ve açık kaynak. Böyle destek olabilirsiniz:', 'Bağış yap', 'Puan ver', 'GitHub’da fikir ve kod'),
  'ru': ('Нравится? Помогите проекту расти.', 'Расширение бесплатное, без рекламы и с открытым кодом. Чем можно помочь:', 'Пожертвовать', 'Оценить', 'Идеи и код на GitHub'),
  'ja': ('気に入りましたか？応援してください。', '無料・広告なし・オープンソースです。応援の方法：', '寄付する', '評価する', 'GitHub でアイデアやコード'),
  'ko': ('마음에 드셨나요? 성장을 도와주세요.', '무료이고 광고가 없으며 오픈 소스입니다. 이렇게 도울 수 있어요:', '후원하기', '평가하기', 'GitHub에서 아이디어와 코드'),
  'zh_CN': ('喜欢吗？帮它继续成长。', '免费、无广告、开源。你可以这样支持：', '捐赠', '评分', '在 GitHub 提想法和代码'),
  'zh_TW': ('喜歡嗎？幫它繼續成長。', '免費、無廣告、開源。你可以這樣支持：', '捐款', '評分', '在 GitHub 提想法和程式碼'),
}
for _lang, _t in SUPPORT.items():
    L[_lang].update(zip(['supportTitle', 'supportText', 'supportDonate', 'supportRate', 'supportIdeas'], _t))

# Índice con enlaces (2.2.10): casilla y título
TOC_WORD = {'es': 'Índice', 'en': 'Contents', 'fr': 'Sommaire', 'de': 'Inhalt', 'it': 'Indice', 'pt_BR': 'Índice', 'pt_PT': 'Índice',
            'nl': 'Inhoud', 'pl': 'Spis treści', 'tr': 'İçindekiler', 'ru': 'Оглавление', 'ja': '目次', 'ko': '목차', 'zh_CN': '目录', 'zh_TW': '目錄'}
for _lang, _t in TOC_WORD.items():
    L[_lang]['toc'] = _t

# Nota final del .md (con el crédito activado): {ai} = la IA o web de origen,
# {name} = el nombre corto de la extensión (enlazado), para que cambie solo con él
MD_CREDIT = {
  'es': 'Conversión desde {ai} facilitada por {name} de Gofio Design',
  'en': 'Converted from {ai} with {name} by Gofio Design',
  'fr': 'Conversion depuis {ai} réalisée avec {name} de Gofio Design',
  'de': 'Konvertiert aus {ai} mit {name} von Gofio Design',
  'it': 'Conversione da {ai} realizzata con {name} di Gofio Design',
  'pt_BR': 'Conversão de {ai} feita com {name}, da Gofio Design',
  'pt_PT': 'Conversão de {ai} feita com {name}, da Gofio Design',
  'nl': 'Omgezet vanuit {ai} met {name} van Gofio Design',
  'pl': 'Konwersja z {ai} za pomocą {name} od Gofio Design',
  'tr': '{ai} kaynağından Gofio Design’ın {name} uzantısıyla dönüştürüldü',
  'ru': 'Преобразовано из {ai} с помощью {name} от Gofio Design',
  'ja': '{ai} から Gofio Design の {name} で変換',
  'ko': 'Gofio Design의 {name}(으)로 {ai}에서 변환',
  'zh_CN': '由 Gofio Design 的 {name} 从 {ai} 转换',
  'zh_TW': '由 Gofio Design 的 {name} 從 {ai} 轉換',
}
for _lang, _t in MD_CREDIT.items():
    L[_lang]['mdCredit'] = _t

# Pasar el chat a otra IA: fila «Pasar a:», menú «Mis IAs», instrucción para la
# IA de destino ({ai} = IA de origen), botón que se pone en su cuadro de texto
# y aviso tras pulsar ({ai} = IA de destino)
SEND_KEYS = ['sendTo', 'myAis', 'myAisHint', 'otherMode', 'reuseTab', 'addHandoff', 'noTargets', 'handoffPrompt', 'handoffCode', 'pasteHere', 'pasteClose', 'sentButton', 'sentClipboard']
SEND = {
  'es': ('Pasar a:', 'Mis IAs',
         'Marca las IAs que usas y aparecerán como botones. Chrome te pedirá permiso para cada web: con él, la extensión encuentra su pestaña y pone un botón «Pegar aquí el chat» en el cuadro de texto.',
         'Otro modo', 'Usar su pestaña si ya está abierta', 'Añadir una instrucción para la IA', 'Elige tus IAs',
         'Te paso una conversación que tuve con {ai}, en Markdown. Léela entera, resume en pocas líneas dónde nos quedamos y espera mi siguiente instrucción. No respondas a los mensajes antiguos.',
         'Te paso una conversación que tuve con {ai}, en Markdown. Úsala como contexto y especificación de la tarea: antes de cambiar nada, resume lo acordado y propón los pasos.',
         'Pegar aquí el chat', 'Cerrar', 'Copiado. En {ai}, pulsa «Pegar aquí el chat» (o Ctrl+V).', 'Copiado. En {ai}, pega con Ctrl+V.'),
  'en': ('Send to:', 'My AIs',
         'Tick the AIs you use and they will appear as buttons. Chrome will ask for permission for each site: with it, the extension finds its tab and adds a “Paste chat here” button to the text box.',
         'Other mode', 'Use its tab if already open', 'Add an instruction for the AI', 'Choose your AIs',
         'Here is a conversation I had with {ai}, in Markdown. Read all of it, sum up in a few lines where we left off and wait for my next instruction. Do not reply to the old messages.',
         'Here is a conversation I had with {ai}, in Markdown. Use it as context and as the spec for the task: before changing anything, sum up what was agreed and propose the steps.',
         'Paste chat here', 'Close', 'Copied. In {ai}, click “Paste chat here” (or Ctrl+V).', 'Copied. In {ai}, paste with Ctrl+V.'),
  'fr': ('Envoyer à :', 'Mes IA',
         'Cochez les IA que vous utilisez : elles apparaîtront comme boutons. Chrome demandera l’autorisation pour chaque site ; avec elle, l’extension trouve son onglet et ajoute un bouton « Coller le chat ici » dans la zone de texte.',
         'Autre mode', 'Utiliser son onglet s’il est déjà ouvert', 'Ajouter une consigne pour l’IA', 'Choisissez vos IA',
         'Voici une conversation que j’ai eue avec {ai}, en Markdown. Lis-la en entier, résume en quelques lignes où nous en étions et attends ma prochaine consigne. Ne réponds pas aux anciens messages.',
         'Voici une conversation que j’ai eue avec {ai}, en Markdown. Utilise-la comme contexte et cahier des charges de la tâche : avant de modifier quoi que ce soit, résume ce qui a été convenu et propose les étapes.',
         'Coller le chat ici', 'Fermer', 'Copié. Dans {ai}, cliquez sur « Coller le chat ici » (ou Ctrl+V).', 'Copié. Dans {ai}, collez avec Ctrl+V.'),
  'de': ('Senden an:', 'Meine KIs',
         'Hake die KIs an, die du nutzt – sie erscheinen als Schaltflächen. Chrome fragt für jede Website nach einer Berechtigung: Damit findet die Erweiterung ihren Tab und fügt im Textfeld eine Schaltfläche „Chat hier einfügen“ hinzu.',
         'Anderer Modus', 'Vorhandenen Tab verwenden, falls offen', 'Anweisung für die KI hinzufügen', 'KIs auswählen',
         'Hier ist ein Gespräch, das ich mit {ai} geführt habe, in Markdown. Lies es ganz, fasse in wenigen Zeilen zusammen, wo wir stehengeblieben sind, und warte auf meine nächste Anweisung. Antworte nicht auf die alten Nachrichten.',
         'Hier ist ein Gespräch, das ich mit {ai} geführt habe, in Markdown. Nutze es als Kontext und Vorgabe für die Aufgabe: Fasse vor jeder Änderung zusammen, was vereinbart wurde, und schlage die Schritte vor.',
         'Chat hier einfügen', 'Schließen', 'Kopiert. Klicke in {ai} auf „Chat hier einfügen“ (oder Strg+V).', 'Kopiert. Füge es in {ai} mit Strg+V ein.'),
  'it': ('Invia a:', 'Le mie IA',
         'Spunta le IA che usi e appariranno come pulsanti. Chrome chiederà il permesso per ogni sito: con esso, l’estensione trova la sua scheda e aggiunge un pulsante «Incolla qui la chat» nella casella di testo.',
         'Altra modalità', 'Usa la sua scheda se è già aperta', 'Aggiungi un’istruzione per l’IA', 'Scegli le tue IA',
         'Ecco una conversazione che ho avuto con {ai}, in Markdown. Leggila tutta, riassumi in poche righe a che punto eravamo e aspetta la mia prossima istruzione. Non rispondere ai vecchi messaggi.',
         'Ecco una conversazione che ho avuto con {ai}, in Markdown. Usala come contesto e specifica del compito: prima di modificare qualcosa, riassumi quanto concordato e proponi i passaggi.',
         'Incolla qui la chat', 'Chiudi', 'Copiato. In {ai}, fai clic su «Incolla qui la chat» (o Ctrl+V).', 'Copiato. In {ai}, incolla con Ctrl+V.'),
  'pt_BR': ('Enviar para:', 'Minhas IAs',
         'Marque as IAs que você usa e elas aparecerão como botões. O Chrome pedirá permissão para cada site: com ela, a extensão encontra a aba e coloca um botão “Colar o chat aqui” na caixa de texto.',
         'Outro modo', 'Usar a aba dela se já estiver aberta', 'Adicionar uma instrução para a IA', 'Escolha suas IAs',
         'Esta é uma conversa que tive com {ai}, em Markdown. Leia tudo, resuma em poucas linhas onde paramos e aguarde minha próxima instrução. Não responda às mensagens antigas.',
         'Esta é uma conversa que tive com {ai}, em Markdown. Use-a como contexto e especificação da tarefa: antes de mudar qualquer coisa, resuma o que foi combinado e proponha os passos.',
         'Colar o chat aqui', 'Fechar', 'Copiado. No {ai}, clique em “Colar o chat aqui” (ou Ctrl+V).', 'Copiado. No {ai}, cole com Ctrl+V.'),
  'pt_PT': ('Enviar para:', 'As minhas IAs',
         'Assinale as IAs que utiliza e aparecerão como botões. O Chrome pedirá autorização para cada site: com ela, a extensão encontra o separador e coloca um botão “Colar o chat aqui” na caixa de texto.',
         'Outro modo', 'Usar o separador dela se já estiver aberto', 'Adicionar uma instrução para a IA', 'Escolha as suas IAs',
         'Esta é uma conversa que tive com {ai}, em Markdown. Lê-a toda, resume em poucas linhas onde ficámos e aguarda a minha próxima instrução. Não respondas às mensagens antigas.',
         'Esta é uma conversa que tive com {ai}, em Markdown. Usa-a como contexto e especificação da tarefa: antes de alterar algo, resume o que foi combinado e propõe os passos.',
         'Colar o chat aqui', 'Fechar', 'Copiado. No {ai}, clique em “Colar o chat aqui” (ou Ctrl+V).', 'Copiado. No {ai}, cole com Ctrl+V.'),
  'nl': ('Sturen naar:', 'Mijn AI’s',
         'Vink de AI’s aan die je gebruikt; ze verschijnen als knoppen. Chrome vraagt per website om toestemming: daarmee vindt de extensie het tabblad en zet een knop ‘Chat hier plakken’ in het tekstvak.',
         'Andere modus', 'Open tabblad gebruiken als dat er is', 'Instructie voor de AI toevoegen', 'Kies je AI’s',
         'Hier is een gesprek dat ik met {ai} had, in Markdown. Lees het helemaal, vat in een paar regels samen waar we gebleven waren en wacht op mijn volgende instructie. Reageer niet op de oude berichten.',
         'Hier is een gesprek dat ik met {ai} had, in Markdown. Gebruik het als context en specificatie van de taak: vat vóór je iets wijzigt samen wat is afgesproken en stel de stappen voor.',
         'Chat hier plakken', 'Sluiten', 'Gekopieerd. Klik in {ai} op ‘Chat hier plakken’ (of Ctrl+V).', 'Gekopieerd. Plak in {ai} met Ctrl+V.'),
  'pl': ('Wyślij do:', 'Moje AI',
         'Zaznacz AI, z których korzystasz, a pojawią się jako przyciski. Chrome poprosi o zgodę dla każdej strony: dzięki niej rozszerzenie znajdzie kartę i doda w polu tekstowym przycisk „Wklej tutaj czat”.',
         'Inny tryb', 'Użyj otwartej karty, jeśli jest', 'Dodaj instrukcję dla AI', 'Wybierz swoje AI',
         'Oto rozmowa, którą prowadziłem z {ai}, w Markdown. Przeczytaj ją całą, podsumuj w kilku zdaniach, na czym skończyliśmy, i poczekaj na moje następne polecenie. Nie odpowiadaj na stare wiadomości.',
         'Oto rozmowa, którą prowadziłem z {ai}, w Markdown. Użyj jej jako kontekstu i specyfikacji zadania: zanim cokolwiek zmienisz, podsumuj ustalenia i zaproponuj kroki.',
         'Wklej tutaj czat', 'Zamknij', 'Skopiowano. W {ai} kliknij „Wklej tutaj czat” (lub Ctrl+V).', 'Skopiowano. W {ai} wklej przez Ctrl+V.'),
  'tr': ('Gönder:', 'Yapay zekâlarım',
         'Kullandığın yapay zekâları işaretle; düğme olarak görünürler. Chrome her site için izin ister: bu izinle uzantı sekmesini bulur ve metin kutusuna “Sohbeti buraya yapıştır” düğmesi ekler.',
         'Diğer mod', 'Açıksa onun sekmesini kullan', 'Yapay zekâ için talimat ekle', 'Yapay zekâlarını seç',
         '{ai} ile yaptığım bir sohbeti Markdown olarak gönderiyorum. Tamamını oku, kaldığımız yeri birkaç satırda özetle ve bir sonraki talimatımı bekle. Eski mesajlara yanıt verme.',
         '{ai} ile yaptığım bir sohbeti Markdown olarak gönderiyorum. Bunu görevin bağlamı ve tanımı olarak kullan: bir şey değiştirmeden önce kararlaştırılanları özetle ve adımları öner.',
         'Sohbeti buraya yapıştır', 'Kapat', 'Kopyalandı. {ai} içinde “Sohbeti buraya yapıştır”a tıkla (veya Ctrl+V).', 'Kopyalandı. {ai} içinde Ctrl+V ile yapıştır.'),
  'ru': ('Передать в:', 'Мои ИИ',
         'Отметьте ИИ, которыми пользуетесь, — они появятся в виде кнопок. Chrome попросит разрешение для каждого сайта: с ним расширение найдёт вкладку и добавит в поле ввода кнопку «Вставить чат сюда».',
         'Другой режим', 'Использовать открытую вкладку', 'Добавить инструкцию для ИИ', 'Выберите свои ИИ',
         'Вот мой разговор с {ai} в формате Markdown. Прочитай его целиком, кратко опиши, на чём мы остановились, и жди моей следующей инструкции. Не отвечай на старые сообщения.',
         'Вот мой разговор с {ai} в формате Markdown. Используй его как контекст и описание задачи: прежде чем что-то менять, кратко изложи договорённости и предложи шаги.',
         'Вставить чат сюда', 'Закрыть', 'Скопировано. В {ai} нажмите «Вставить чат сюда» (или Ctrl+V).', 'Скопировано. В {ai} вставьте через Ctrl+V.'),
  'ja': ('送信先：', 'マイ AI',
         '使っている AI にチェックを入れるとボタンとして表示されます。サイトごとに Chrome が許可を求めます。許可すると、拡張機能がそのタブを見つけ、入力欄に「ここにチャットを貼り付け」ボタンを表示します。',
         '別のモード', '開いているタブがあれば使う', 'AI への指示を追加', 'AI を選ぶ',
         '{ai} との会話を Markdown で渡します。すべて読み、どこまで進んだかを数行で要約して、次の指示を待ってください。過去のメッセージには返答しないでください。',
         '{ai} との会話を Markdown で渡します。タスクの背景と仕様として使ってください。何かを変更する前に、合意した内容を要約し、手順を提案してください。',
         'ここにチャットを貼り付け', '閉じる', 'コピーしました。{ai} で「ここにチャットを貼り付け」を押してください（または Ctrl+V）。', 'コピーしました。{ai} で Ctrl+V で貼り付けてください。'),
  'ko': ('보내기:', '내 AI',
         '사용하는 AI를 선택하면 버튼으로 표시됩니다. 사이트마다 Chrome이 권한을 요청합니다. 허용하면 확장 프로그램이 해당 탭을 찾아 입력란에 “여기에 채팅 붙여넣기” 버튼을 추가합니다.',
         '다른 모드', '열린 탭이 있으면 사용', 'AI용 안내 추가', 'AI 선택',
         '{ai}와(과) 나눈 대화를 Markdown으로 전달합니다. 전부 읽고 어디까지 진행했는지 몇 줄로 요약한 뒤 다음 지시를 기다려 주세요. 이전 메시지에는 답하지 마세요.',
         '{ai}와(과) 나눈 대화를 Markdown으로 전달합니다. 작업의 맥락과 명세로 사용하세요. 무엇이든 바꾸기 전에 합의한 내용을 요약하고 단계를 제안해 주세요.',
         '여기에 채팅 붙여넣기', '닫기', '복사됨. {ai}에서 “여기에 채팅 붙여넣기”를 누르세요(또는 Ctrl+V).', '복사됨. {ai}에서 Ctrl+V로 붙여넣으세요.'),
  'zh_CN': ('发送到：', '我的 AI',
         '勾选你使用的 AI，它们会显示为按钮。Chrome 会为每个网站请求权限：获得权限后，扩展程序会找到其标签页，并在输入框中添加“在此粘贴聊天”按钮。',
         '其他模式', '如已打开则使用其标签页', '为 AI 添加说明', '选择你的 AI',
         '这是我与 {ai} 的一段对话，格式为 Markdown。请完整阅读，用几行概括我们进行到哪里，然后等待我的下一条指示。不要回复旧消息。',
         '这是我与 {ai} 的一段对话，格式为 Markdown。请把它作为任务的背景和需求：在做任何修改之前，先概括已达成的共识并提出步骤。',
         '在此粘贴聊天', '关闭', '已复制。在 {ai} 中点击“在此粘贴聊天”（或按 Ctrl+V）。', '已复制。在 {ai} 中按 Ctrl+V 粘贴。'),
  'zh_TW': ('傳送到：', '我的 AI',
         '勾選你使用的 AI，它們會顯示為按鈕。Chrome 會為每個網站要求權限：取得權限後，擴充功能會找到其分頁，並在輸入框中加入「在此貼上聊天」按鈕。',
         '其他模式', '如已開啟則使用其分頁', '為 AI 加入說明', '選擇你的 AI',
         '這是我與 {ai} 的一段對話，格式為 Markdown。請完整閱讀，用幾行概括我們進行到哪裡，然後等待我的下一個指示。不要回覆舊訊息。',
         '這是我與 {ai} 的一段對話，格式為 Markdown。請把它當作任務的背景與規格：在做任何修改之前，先概括已達成的共識並提出步驟。',
         '在此貼上聊天', '關閉', '已複製。在 {ai} 中點選「在此貼上聊天」（或按 Ctrl+V）。', '已複製。在 {ai} 中按 Ctrl+V 貼上。'),
}
for _lang, _t in SEND.items():
    assert len(_t) == len(SEND_KEYS), _lang
    L[_lang].update(zip(SEND_KEYS, _t))

# Opciones de la extensión y paso 4 de la bienvenida: elegir «Mis IAs»
OPTIONS = {
  'es': ('Opciones', 'Elige tus IAs', 'Marca las IAs que usas para pasarles un chat con un clic desde la vista de impresión. Chrome te pedirá permiso para cada web. Puedes cambiarlo cuando quieras en las opciones de la extensión.'),
  'en': ('Options', 'Choose your AIs', 'Tick the AIs you use to send them a chat with one click from the print view. Chrome will ask for permission for each site. You can change this any time in the extension options.'),
  'fr': ('Options', 'Choisissez vos IA', 'Cochez les IA que vous utilisez pour leur envoyer un chat en un clic depuis la vue d’impression. Chrome demandera l’autorisation pour chaque site. Vous pouvez le modifier à tout moment dans les options de l’extension.'),
  'de': ('Optionen', 'Wähle deine KIs', 'Hake die KIs an, die du nutzt, um ihnen einen Chat mit einem Klick aus der Druckansicht zu senden. Chrome fragt für jede Website nach einer Berechtigung. Du kannst das jederzeit in den Optionen der Erweiterung ändern.'),
  'it': ('Opzioni', 'Scegli le tue IA', 'Spunta le IA che usi per inviare loro una chat con un clic dalla vista di stampa. Chrome chiederà il permesso per ogni sito. Puoi cambiarlo quando vuoi nelle opzioni dell’estensione.'),
  'pt_BR': ('Opções', 'Escolha suas IAs', 'Marque as IAs que você usa para enviar um chat a elas com um clique na visualização de impressão. O Chrome pedirá permissão para cada site. Você pode mudar isso quando quiser nas opções da extensão.'),
  'pt_PT': ('Opções', 'Escolha as suas IAs', 'Assinale as IAs que utiliza para lhes enviar um chat com um clique a partir da vista de impressão. O Chrome pedirá autorização para cada site. Pode alterar isto quando quiser nas opções da extensão.'),
  'nl': ('Opties', 'Kies je AI’s', 'Vink de AI’s aan die je gebruikt om ze met één klik een chat te sturen vanuit de afdrukweergave. Chrome vraagt per website om toestemming. Je kunt dit altijd wijzigen in de opties van de extensie.'),
  'pl': ('Opcje', 'Wybierz swoje AI', 'Zaznacz AI, z których korzystasz, aby jednym kliknięciem przekazać im czat z widoku wydruku. Chrome poprosi o zgodę dla każdej strony. Możesz to zmienić w dowolnej chwili w opcjach rozszerzenia.'),
  'tr': ('Seçenekler', 'Yapay zekâlarını seç', 'Yazdırma görünümünden tek tıkla sohbet göndermek için kullandığın yapay zekâları işaretle. Chrome her site için izin ister. Bunu istediğin zaman uzantı seçeneklerinden değiştirebilirsin.'),
  'ru': ('Настройки', 'Выберите свои ИИ', 'Отметьте ИИ, которыми пользуетесь, чтобы передавать им чат одним щелчком из режима печати. Chrome попросит разрешение для каждого сайта. Это можно изменить в любой момент в настройках расширения.'),
  'ja': ('オプション', 'AI を選ぶ', '使っている AI にチェックを入れると、印刷ビューからワンクリックでチャットを渡せます。サイトごとに Chrome が許可を求めます。拡張機能のオプションでいつでも変更できます。'),
  'ko': ('옵션', 'AI 선택', '사용하는 AI를 선택하면 인쇄 보기에서 클릭 한 번으로 채팅을 보낼 수 있습니다. 사이트마다 Chrome이 권한을 요청합니다. 확장 프로그램 옵션에서 언제든지 바꿀 수 있습니다.'),
  'zh_CN': ('选项', '选择你的 AI', '勾选你使用的 AI，即可在打印视图中一键把聊天发送给它们。Chrome 会为每个网站请求权限。你可以随时在扩展程序的选项中更改。'),
  'zh_TW': ('選項', '選擇你的 AI', '勾選你使用的 AI，即可在列印檢視中一鍵把聊天傳送給它們。Chrome 會為每個網站要求權限。你可以隨時在擴充功能的選項中變更。'),
}
for _lang, _t in OPTIONS.items():
    L[_lang].update(zip(['optionsTitle', 'step4Title', 'step4Text'], _t))

# Bienvenida (2.2.0): PDF y Markdown, cuatro pasos, paso 4 «Mis IAs», privacidad
# con el traspaso y truco para volver a las opciones
WELCOME_22 = {'es': ('Guarda en PDF o en Markdown tus conversaciones con cualquier IA, en una vista limpia sin menús ni botones, o pásalas a otra IA para seguir allí. Así se usa, en cuatro pasos:', 'Guarda el PDF o el Markdown', 'Se abre una pestaña con la vista limpia. Ajusta lo que quieras (título, tamaño, mostrar u ocultar tus mensajes) y pulsa <strong>Imprimir / Guardar PDF</strong> (en el destino elige «Guardar como PDF») o <strong>Descargar .md</strong>.', 'Marca las IAs que usas. En la vista limpia tendrás un botón para cada una: copia el chat, abre esa IA y pone allí un botón <strong>Pegar aquí el chat</strong>, que lo adjunta como archivo .md con una instrucción. Nunca se envía solo: lo revisas y lo envías tú. Chrome te pedirá permiso para cada web.', 'La extensión solo lee la pestaña cuando pulsas el icono. Todo se procesa en tu navegador y no se envía a ningún servidor; el chat solo llega a otra IA si tú pulsas su botón.', 'Para cambiar tus IAs más tarde: clic derecho en el icono de la extensión → <strong>Opciones</strong>.'), 'en': ('Save your conversations with any AI as PDF or Markdown, in a clean view without menus or buttons, or pass them to another AI to carry on there. Here is how, in four steps:', 'Save the PDF or the Markdown', 'A tab opens with the clean view. Adjust what you like (title, size, show or hide your messages) and click <strong>Print / Save PDF</strong> (choose “Save as PDF” as the destination) or <strong>Download .md</strong>.', 'Tick the AIs you use. The clean view will have a button for each one: it copies the chat, opens that AI and adds a <strong>Paste chat here</strong> button there, which attaches it as a .md file with an instruction. Nothing is ever sent on its own: you review it and send it. Chrome will ask for permission for each site.', 'The extension only reads the tab when you click the icon. Everything is processed in your browser and nothing is sent to any server; the chat only reaches another AI if you click its button.', 'To change your AIs later: right-click the extension icon → <strong>Options</strong>.'), 'fr': ('Enregistrez en PDF ou en Markdown vos conversations avec n’importe quelle IA, dans une vue épurée sans menus ni boutons, ou passez-les à une autre IA pour continuer là-bas. Voici comment, en quatre étapes :', 'Enregistrez le PDF ou le Markdown', 'Un onglet s’ouvre avec la vue épurée. Réglez ce que vous voulez (titre, taille, afficher ou masquer vos messages) et cliquez sur <strong>Imprimer / Enregistrer en PDF</strong> (choisissez « Enregistrer au format PDF » comme destination) ou <strong>Télécharger .md</strong>.', 'Cochez les IA que vous utilisez. La vue épurée aura un bouton pour chacune : il copie le chat, ouvre cette IA et y ajoute un bouton <strong>Coller le chat ici</strong>, qui le joint en fichier .md avec une consigne. Rien n’est jamais envoyé tout seul : vous vérifiez et vous envoyez. Chrome demandera l’autorisation pour chaque site.', 'L’extension ne lit l’onglet que lorsque vous cliquez sur l’icône. Tout est traité dans votre navigateur et rien n’est envoyé à un serveur ; le chat n’arrive à une autre IA que si vous cliquez sur son bouton.', 'Pour changer vos IA plus tard : clic droit sur l’icône de l’extension → <strong>Options</strong>.'), 'de': ('Speichere deine Gespräche mit jeder KI als PDF oder Markdown, in einer aufgeräumten Ansicht ohne Menüs und Schaltflächen, oder gib sie an eine andere KI weiter, um dort weiterzumachen. So geht’s in vier Schritten:', 'PDF oder Markdown speichern', 'Es öffnet sich ein Tab mit der aufgeräumten Ansicht. Passe an, was du möchtest (Titel, Größe, eigene Nachrichten ein- oder ausblenden), und klicke auf <strong>Drucken / Als PDF speichern</strong> (als Ziel „Als PDF speichern“ wählen) oder <strong>.md herunterladen</strong>.', 'Hake die KIs an, die du nutzt. In der aufgeräumten Ansicht gibt es für jede eine Schaltfläche: Sie kopiert den Chat, öffnet diese KI und fügt dort eine Schaltfläche <strong>Chat hier einfügen</strong> hinzu, die ihn als .md-Datei mit einer Anweisung anhängt. Nichts wird von selbst gesendet: Du prüfst und sendest. Chrome fragt für jede Website nach einer Berechtigung.', 'Die Erweiterung liest den Tab nur, wenn du auf das Symbol klickst. Alles wird in deinem Browser verarbeitet und nichts an einen Server gesendet; der Chat gelangt nur zu einer anderen KI, wenn du auf ihre Schaltfläche klickst.', 'Um deine KIs später zu ändern: Rechtsklick auf das Erweiterungssymbol → <strong>Optionen</strong>.'), 'it': ('Salva in PDF o in Markdown le tue conversazioni con qualsiasi IA, in una vista pulita senza menu né pulsanti, oppure passale a un’altra IA per continuare lì. Ecco come, in quattro passaggi:', 'Salva il PDF o il Markdown', 'Si apre una scheda con la vista pulita. Regola ciò che vuoi (titolo, dimensione, mostrare o nascondere i tuoi messaggi) e fai clic su <strong>Stampa / Salva PDF</strong> (come destinazione scegli «Salva come PDF») o su <strong>Scarica .md</strong>.', 'Spunta le IA che usi. Nella vista pulita avrai un pulsante per ciascuna: copia la chat, apre quell’IA e vi aggiunge un pulsante <strong>Incolla qui la chat</strong>, che la allega come file .md con un’istruzione. Non viene mai inviato nulla da solo: controlli e invii tu. Chrome chiederà il permesso per ogni sito.', 'L’estensione legge la scheda solo quando fai clic sull’icona. Tutto viene elaborato nel browser e nulla viene inviato a un server; la chat arriva a un’altra IA solo se premi il suo pulsante.', 'Per cambiare le tue IA in seguito: clic destro sull’icona dell’estensione → <strong>Opzioni</strong>.'), 'pt_BR': ('Salve em PDF ou em Markdown suas conversas com qualquer IA, em uma visualização limpa sem menus nem botões, ou passe-as para outra IA para continuar lá. Veja como, em quatro passos:', 'Salve o PDF ou o Markdown', 'Abre-se uma aba com a visualização limpa. Ajuste o que quiser (título, tamanho, mostrar ou ocultar suas mensagens) e clique em <strong>Imprimir / Salvar PDF</strong> (no destino, escolha “Salvar como PDF”) ou em <strong>Baixar .md</strong>.', 'Marque as IAs que você usa. Na visualização limpa haverá um botão para cada uma: ele copia o chat, abre essa IA e coloca lá um botão <strong>Colar o chat aqui</strong>, que o anexa como arquivo .md com uma instrução. Nada é enviado sozinho: você revisa e envia. O Chrome pedirá permissão para cada site.', 'A extensão só lê a aba quando você clica no ícone. Tudo é processado no seu navegador e nada é enviado a nenhum servidor; o chat só chega a outra IA se você clicar no botão dela.', 'Para mudar suas IAs depois: clique com o botão direito no ícone da extensão → <strong>Opções</strong>.'), 'pt_PT': ('Guarde em PDF ou em Markdown as suas conversas com qualquer IA, numa vista limpa sem menus nem botões, ou passe-as para outra IA para continuar lá. Veja como, em quatro passos:', 'Guarde o PDF ou o Markdown', 'Abre-se um separador com a vista limpa. Ajuste o que quiser (título, tamanho, mostrar ou ocultar as suas mensagens) e clique em <strong>Imprimir / Guardar PDF</strong> (no destino, escolha “Guardar como PDF”) ou em <strong>Transferir .md</strong>.', 'Assinale as IAs que utiliza. Na vista limpa terá um botão para cada uma: copia o chat, abre essa IA e coloca lá um botão <strong>Colar o chat aqui</strong>, que o anexa como ficheiro .md com uma instrução. Nada é enviado sozinho: revê e envia você. O Chrome pedirá autorização para cada site.', 'A extensão só lê o separador quando clica no ícone. Tudo é processado no seu navegador e nada é enviado para nenhum servidor; o chat só chega a outra IA se clicar no botão dela.', 'Para alterar as suas IAs mais tarde: clique com o botão direito no ícone da extensão → <strong>Opções</strong>.'), 'nl': ('Bewaar je gesprekken met elke AI als PDF of Markdown, in een overzichtelijke weergave zonder menu’s of knoppen, of geef ze door aan een andere AI om daar verder te gaan. Zo werkt het, in vier stappen:', 'Bewaar de PDF of de Markdown', 'Er opent een tabblad met de overzichtelijke weergave. Pas aan wat je wilt (titel, grootte, je eigen berichten tonen of verbergen) en klik op <strong>Afdrukken / PDF opslaan</strong> (kies ‘Opslaan als PDF’ als bestemming) of op <strong>.md downloaden</strong>.', 'Vink de AI’s aan die je gebruikt. In de overzichtelijke weergave krijg je voor elk een knop: die kopieert de chat, opent die AI en zet daar een knop <strong>Chat hier plakken</strong>, die hem als .md-bestand met een instructie bijvoegt. Er wordt nooit iets vanzelf verstuurd: jij controleert en verstuurt. Chrome vraagt per website om toestemming.', 'De extensie leest het tabblad alleen als je op het pictogram klikt. Alles wordt in je browser verwerkt en niets wordt naar een server gestuurd; de chat komt alleen bij een andere AI als jij op de knop ervan klikt.', 'Je AI’s later wijzigen: klik met rechts op het extensiepictogram → <strong>Opties</strong>.'), 'pl': ('Zapisuj rozmowy z dowolną AI jako PDF lub Markdown, w czystym widoku bez menu i przycisków, albo przekaż je innej AI, by tam kontynuować. Oto jak, w czterech krokach:', 'Zapisz PDF lub Markdown', 'Otworzy się karta z czystym widokiem. Dostosuj, co chcesz (tytuł, rozmiar, pokazywanie lub ukrywanie swoich wiadomości), i kliknij <strong>Drukuj / Zapisz PDF</strong> (jako miejsce docelowe wybierz „Zapisz jako PDF”) lub <strong>Pobierz .md</strong>.', 'Zaznacz AI, z których korzystasz. W czystym widoku pojawi się przycisk dla każdej z nich: kopiuje czat, otwiera tę AI i dodaje tam przycisk <strong>Wklej tutaj czat</strong>, który dołącza go jako plik .md z instrukcją. Nic nie wysyła się samo: sprawdzasz i wysyłasz sam. Chrome poprosi o zgodę dla każdej strony.', 'Rozszerzenie odczytuje kartę tylko po kliknięciu ikony. Wszystko jest przetwarzane w przeglądarce i nic nie trafia na żaden serwer; czat trafia do innej AI tylko wtedy, gdy klikniesz jej przycisk.', 'Aby później zmienić swoje AI: kliknij prawym przyciskiem ikonę rozszerzenia → <strong>Opcje</strong>.'), 'tr': ('Herhangi bir yapay zekâyla sohbetlerini menü ve düğme olmadan temiz bir görünümde PDF veya Markdown olarak kaydet ya da orada devam etmek için başka bir yapay zekâya aktar. Dört adımda şöyle kullanılır:', 'PDF veya Markdown olarak kaydet', 'Temiz görünümle bir sekme açılır. İstediğini ayarla (başlık, boyut, kendi mesajlarını göster veya gizle) ve <strong>Yazdır / PDF olarak kaydet</strong>e (hedef olarak “PDF olarak kaydet”i seç) ya da <strong>.md indir</strong>e tıkla.', 'Kullandığın yapay zekâları işaretle. Temiz görünümde her biri için bir düğme olur: sohbeti kopyalar, o yapay zekâyı açar ve oraya bir <strong>Sohbeti buraya yapıştır</strong> düğmesi ekler; bu düğme sohbeti bir talimatla birlikte .md dosyası olarak ekler. Hiçbir şey kendiliğinden gönderilmez: sen kontrol edip gönderirsin. Chrome her site için izin ister.', 'Uzantı sekmeyi yalnızca simgeye tıkladığında okur. Her şey tarayıcında işlenir ve hiçbir sunucuya gönderilmez; sohbet başka bir yapay zekâya yalnızca onun düğmesine tıklarsan ulaşır.', 'Yapay zekâlarını daha sonra değiştirmek için: uzantı simgesine sağ tıkla → <strong>Seçenekler</strong>.'), 'ru': ('Сохраняйте разговоры с любым ИИ в PDF или Markdown в чистом виде без меню и кнопок или передавайте их другому ИИ, чтобы продолжить там. Вот как, в четыре шага:', 'Сохраните PDF или Markdown', 'Откроется вкладка с чистым видом. Настройте что хотите (заголовок, размер, показывать или скрывать свои сообщения) и нажмите <strong>Печать / Сохранить PDF</strong> (в качестве принтера выберите «Сохранить как PDF») или <strong>Скачать .md</strong>.', 'Отметьте ИИ, которыми пользуетесь. В чистом виде для каждого появится кнопка: она копирует чат, открывает этот ИИ и добавляет там кнопку <strong>Вставить чат сюда</strong>, которая прикрепляет его файлом .md с инструкцией. Ничего не отправляется само: вы проверяете и отправляете. Chrome попросит разрешение для каждого сайта.', 'Расширение читает вкладку, только когда вы нажимаете на значок. Всё обрабатывается в браузере и никуда не отправляется; чат попадает к другому ИИ, только если вы нажмёте его кнопку.', 'Чтобы позже изменить свои ИИ: щёлкните правой кнопкой по значку расширения → <strong>Параметры</strong>.'), 'ja': ('あらゆる AI との会話を、メニューやボタンのないすっきりした表示で PDF や Markdown に保存したり、別の AI に渡して続きをしたりできます。使い方は 4 ステップです：', 'PDF または Markdown で保存', 'すっきりした表示のタブが開きます。タイトル、文字サイズ、自分のメッセージの表示・非表示などを調整し、<strong>印刷 / PDF に保存</strong>（送信先で「PDF に保存」を選択）または <strong>.md をダウンロード</strong> を押します。', '使っている AI にチェックを入れます。すっきりした表示に AI ごとのボタンが出ます。ボタンはチャットをコピーしてその AI を開き、<strong>ここにチャットを貼り付け</strong> ボタンを表示します。押すと指示文付きの .md ファイルとして添付されます。勝手に送信されることはありません。確認して自分で送信します。サイトごとに Chrome が許可を求めます。', '拡張機能がタブを読み取るのはアイコンを押したときだけです。すべてブラウザ内で処理され、サーバーには何も送信されません。チャットが別の AI に届くのは、あなたがそのボタンを押したときだけです。', 'あとで AI を変更するには：拡張機能のアイコンを右クリック → <strong>オプション</strong>。'), 'ko': ('어떤 AI와의 대화든 메뉴나 버튼 없는 깔끔한 화면에서 PDF나 Markdown으로 저장하거나, 다른 AI로 넘겨 거기서 이어 갈 수 있습니다. 사용법은 네 단계입니다:', 'PDF 또는 Markdown으로 저장', '깔끔한 화면의 탭이 열립니다. 제목, 크기, 내 메시지 표시 여부 등을 원하는 대로 조정하고 <strong>인쇄 / PDF로 저장</strong>(대상에서 “PDF로 저장” 선택) 또는 <strong>.md 다운로드</strong>를 누르세요.', '사용하는 AI를 선택하세요. 깔끔한 화면에 AI마다 버튼이 생깁니다. 버튼은 채팅을 복사하고 해당 AI를 연 뒤 <strong>여기에 채팅 붙여넣기</strong> 버튼을 표시하며, 이 버튼은 채팅을 안내문과 함께 .md 파일로 첨부합니다. 저절로 전송되지 않습니다. 직접 확인하고 보내세요. 사이트마다 Chrome이 권한을 요청합니다.', '확장 프로그램은 아이콘을 누를 때만 탭을 읽습니다. 모든 처리는 브라우저에서 이루어지며 어떤 서버에도 전송되지 않습니다. 채팅은 사용자가 해당 버튼을 누를 때만 다른 AI로 전달됩니다.', '나중에 AI를 바꾸려면: 확장 프로그램 아이콘을 마우스 오른쪽 버튼으로 클릭 → <strong>옵션</strong>.'), 'zh_CN': ('将你与任何 AI 的对话以简洁视图（无菜单、无按钮）保存为 PDF 或 Markdown，或交给另一个 AI 继续。只需四步：', '保存 PDF 或 Markdown', '会打开一个简洁视图的标签页。按需调整（标题、字号、显示或隐藏你的消息），然后点击<strong>打印 / 保存为 PDF</strong>（目标打印机选择“另存为 PDF”）或<strong>下载 .md</strong>。', '勾选你使用的 AI。简洁视图中会为每个 AI 显示一个按钮：它会复制聊天、打开该 AI，并在那里显示<strong>在此粘贴聊天</strong>按钮，把聊天作为附带说明的 .md 文件附上。绝不会自动发送：由你检查后发送。Chrome 会为每个网站请求权限。', '扩展程序只在你点击图标时读取标签页。所有处理都在你的浏览器中完成，不会发送到任何服务器；只有你点击某个 AI 的按钮时，聊天才会交给它。', '以后要更改你的 AI：右键点击扩展程序图标 → <strong>选项</strong>。'), 'zh_TW': ('將你與任何 AI 的對話以簡潔檢視（沒有選單和按鈕）儲存為 PDF 或 Markdown，或交給另一個 AI 繼續。只要四個步驟：', '儲存 PDF 或 Markdown', '會開啟一個簡潔檢視的分頁。依需要調整（標題、字級、顯示或隱藏你的訊息），然後點選<strong>列印 / 儲存為 PDF</strong>（目的地選擇「儲存為 PDF」）或<strong>下載 .md</strong>。', '勾選你使用的 AI。簡潔檢視中會為每個 AI 顯示一個按鈕：它會複製聊天、開啟該 AI，並在那裡顯示<strong>在此貼上聊天</strong>按鈕，把聊天作為附帶說明的 .md 檔案附上。絕不會自動傳送：由你檢查後傳送。Chrome 會為每個網站要求權限。', '擴充功能只在你點選圖示時讀取分頁。所有處理都在你的瀏覽器中完成，不會傳送到任何伺服器；只有你點選某個 AI 的按鈕時，聊天才會交給它。', '之後要變更你的 AI：在擴充功能圖示上按右鍵 → <strong>選項</strong>。')}
for _lang, _t in WELCOME_22.items():
    L[_lang].update(zip(['welcomeLead', 'step3Title', 'step3Text', 'step4Text', 'welcomePrivacy', 'tipOptions'], _t))

# Bienvenida: lo próximo (roadmap)
ROADMAP = {'es': ('Lo próximo', 'Elegir qué parte del chat pasar (por ejemplo, solo los últimos mensajes).', 'Pasar un resumen corto en vez del chat entero, para conversaciones muy largas.', 'Devolver la respuesta a la IA de origen con un clic.', '¿Tienes una idea? Cuéntanosla en GitHub'), 'en': ('Coming next', 'Choose which part of the chat to pass on (for example, only the latest messages).', 'Pass a short summary instead of the whole chat, for very long conversations.', 'Send the answer back to the original AI with one click.', 'Have an idea? Tell us on GitHub'), 'fr': ('Prochainement', 'Choisir quelle partie du chat transmettre (par exemple, seulement les derniers messages).', 'Transmettre un court résumé au lieu du chat entier, pour les très longues conversations.', 'Renvoyer la réponse à l’IA d’origine en un clic.', 'Une idée ? Dites-le-nous sur GitHub'), 'de': ('Als Nächstes', 'Auswählen, welcher Teil des Chats weitergegeben wird (zum Beispiel nur die letzten Nachrichten).', 'Bei sehr langen Gesprächen eine kurze Zusammenfassung statt des ganzen Chats weitergeben.', 'Die Antwort mit einem Klick an die ursprüngliche KI zurückgeben.', 'Eine Idee? Schreib uns auf GitHub'), 'it': ('Prossimamente', 'Scegliere quale parte della chat passare (per esempio, solo gli ultimi messaggi).', 'Passare un breve riassunto invece dell’intera chat, per le conversazioni molto lunghe.', 'Rimandare la risposta all’IA di origine con un clic.', 'Hai un’idea? Raccontacela su GitHub'), 'pt_BR': ('Em breve', 'Escolher qual parte do chat passar (por exemplo, só as últimas mensagens).', 'Passar um resumo curto em vez do chat inteiro, para conversas muito longas.', 'Devolver a resposta à IA de origem com um clique.', 'Tem uma ideia? Conte para nós no GitHub'), 'pt_PT': ('Em breve', 'Escolher que parte do chat passar (por exemplo, só as últimas mensagens).', 'Passar um resumo curto em vez do chat inteiro, para conversas muito longas.', 'Devolver a resposta à IA de origem com um clique.', 'Tem uma ideia? Conte-nos no GitHub'), 'nl': ('Binnenkort', 'Kiezen welk deel van de chat je doorgeeft (bijvoorbeeld alleen de laatste berichten).', 'Bij heel lange gesprekken een korte samenvatting doorgeven in plaats van de hele chat.', 'Het antwoord met één klik terugsturen naar de oorspronkelijke AI.', 'Een idee? Vertel het ons op GitHub'), 'pl': ('Wkrótce', 'Wybór, którą część czatu przekazać (na przykład tylko ostatnie wiadomości).', 'Przy bardzo długich rozmowach krótkie podsumowanie zamiast całego czatu.', 'Odesłanie odpowiedzi do pierwotnej AI jednym kliknięciem.', 'Masz pomysł? Napisz do nas na GitHubie'), 'tr': ('Sırada ne var', 'Sohbetin hangi kısmının aktarılacağını seçmek (örneğin yalnızca son mesajlar).', 'Çok uzun sohbetlerde tüm sohbet yerine kısa bir özet aktarmak.', 'Yanıtı tek tıkla ilk yapay zekâya geri göndermek.', 'Bir fikrin mi var? GitHub’da bize yaz'), 'ru': ('Скоро', 'Выбор, какую часть чата передать (например, только последние сообщения).', 'Краткое резюме вместо всего чата для очень длинных разговоров.', 'Возврат ответа исходному ИИ одним щелчком.', 'Есть идея? Напишите нам на GitHub'), 'ja': ('今後の予定', 'チャットのどの部分を渡すかを選べるようにする（例：最新のメッセージだけ）。', 'とても長い会話では、チャット全体の代わりに短い要約を渡す。', 'ワンクリックで回答を元の AI に戻す。', 'アイデアがあれば GitHub で教えてください'), 'ko': ('다음 계획', '채팅의 어느 부분을 넘길지 선택(예: 최근 메시지만).', '매우 긴 대화는 채팅 전체 대신 짧은 요약을 넘기기.', '클릭 한 번으로 답변을 원래 AI로 돌려보내기.', '아이디어가 있나요? GitHub에서 알려 주세요'), 'zh_CN': ('即将推出', '选择要传递聊天的哪一部分（例如只传最近的消息）。', '对于很长的对话，传递简短摘要而不是整个聊天。', '一键把回答送回原来的 AI。', '有想法？在 GitHub 上告诉我们'), 'zh_TW': ('即將推出', '選擇要傳遞聊天的哪一部分（例如只傳最近的訊息）。', '對於很長的對話，傳遞簡短摘要而不是整個聊天。', '一鍵把回答送回原本的 AI。', '有想法嗎？在 GitHub 上告訴我們')}
for _lang, _t in ROADMAP.items():
    L[_lang].update(zip(['roadmapTitle', 'roadmap1', 'roadmap2', 'roadmap3', 'roadmapIdeas'], _t))

# Bienvenida: historial de versiones (una línea por versión; al publicar una
# versión nueva, añade su clave history<versión> a KEYS, aquí o en HISTORY_22, y en welcome.html)
HISTORY = {'es': ('Historial de versiones', 'Pasa el chat a otra IA o a otro modo (Codex, Claude Code) como archivo .md; elige tus IAs en las opciones.', 'Exporta a Markdown. ChatGPT, completo también en los modos Work y Codex.', 'Perplexity, sin respuestas repetidas.', 'Copilot en su nueva web, también con chats largos.', 'Incluye los artefactos de Claude.', 'Vale para cualquier IA y cualquier web, en 15 idiomas.'), 'en': ('Version history', 'Pass the chat to another AI or another mode (Codex, Claude Code) as a .md file; choose your AIs in the options.', 'Export to Markdown. ChatGPT, complete also in Work and Codex modes.', 'Perplexity, without repeated answers.', 'Copilot on its new site, also with long chats.', 'Includes Claude artifacts.', 'Works with any AI and any website, in 15 languages.'), 'fr': ('Historique des versions', 'Passez le chat à une autre IA ou à un autre mode (Codex, Claude Code) en fichier .md ; choisissez vos IA dans les options.', 'Export en Markdown. ChatGPT complet, y compris dans les modes Work et Codex.', 'Perplexity, sans réponses en double.', 'Copilot sur son nouveau site, même avec de longs chats.', 'Inclut les artefacts de Claude.', 'Fonctionne avec toute IA et tout site, en 15 langues.'), 'de': ('Versionsverlauf', 'Chat als .md-Datei an eine andere KI oder einen anderen Modus (Codex, Claude Code) weitergeben; KIs in den Optionen wählen.', 'Export als Markdown. ChatGPT vollständig, auch im Work- und Codex-Modus.', 'Perplexity ohne doppelte Antworten.', 'Copilot auf der neuen Website, auch bei langen Chats.', 'Enthält die Artefakte von Claude.', 'Funktioniert mit jeder KI und jeder Website, in 15 Sprachen.'), 'it': ('Cronologia delle versioni', 'Passa la chat a un’altra IA o a un’altra modalità (Codex, Claude Code) come file .md; scegli le tue IA nelle opzioni.', 'Esporta in Markdown. ChatGPT completo anche nelle modalità Work e Codex.', 'Perplexity, senza risposte ripetute.', 'Copilot sul nuovo sito, anche con chat lunghe.', 'Include gli artefatti di Claude.', 'Funziona con qualsiasi IA e qualsiasi sito, in 15 lingue.'), 'pt_BR': ('Histórico de versões', 'Passe o chat para outra IA ou outro modo (Codex, Claude Code) como arquivo .md; escolha suas IAs nas opções.', 'Exporta para Markdown. ChatGPT completo também nos modos Work e Codex.', 'Perplexity sem respostas repetidas.', 'Copilot no novo site, também com chats longos.', 'Inclui os artefatos do Claude.', 'Funciona com qualquer IA e qualquer site, em 15 idiomas.'), 'pt_PT': ('Histórico de versões', 'Passe o chat para outra IA ou outro modo (Codex, Claude Code) como ficheiro .md; escolha as suas IAs nas opções.', 'Exporta para Markdown. ChatGPT completo também nos modos Work e Codex.', 'Perplexity sem respostas repetidas.', 'Copilot no novo site, também com chats longos.', 'Inclui os artefactos do Claude.', 'Funciona com qualquer IA e qualquer site, em 15 idiomas.'), 'nl': ('Versiegeschiedenis', 'Geef de chat als .md-bestand door aan een andere AI of modus (Codex, Claude Code); kies je AI’s in de opties.', 'Exporteren naar Markdown. ChatGPT volledig, ook in de modi Work en Codex.', 'Perplexity zonder dubbele antwoorden.', 'Copilot op de nieuwe website, ook met lange chats.', 'Neemt de artefacten van Claude mee.', 'Werkt met elke AI en elke website, in 15 talen.'), 'pl': ('Historia wersji', 'Przekazywanie czatu innej AI lub w inny tryb (Codex, Claude Code) jako plik .md; wybór AI w opcjach.', 'Eksport do Markdown. ChatGPT w całości, także w trybach Work i Codex.', 'Perplexity bez powtórzonych odpowiedzi.', 'Copilot na nowej stronie, także przy długich czatach.', 'Artefakty Claude w wydruku.', 'Działa z każdą AI i każdą stroną, w 15 językach.'), 'tr': ('Sürüm geçmişi', 'Sohbeti .md dosyası olarak başka bir yapay zekâya veya moda (Codex, Claude Code) aktar; yapay zekâlarını seçeneklerden seç.', 'Markdown’a aktarma. ChatGPT, Work ve Codex modlarında da eksiksiz.', 'Perplexity, tekrarlanan yanıtlar olmadan.', 'Copilot yeni sitesinde, uzun sohbetlerde de.', 'Claude yapıtlarını da içerir.', 'Her yapay zekâ ve her sitede, 15 dilde çalışır.'), 'ru': ('История версий', 'Передача чата другому ИИ или в другой режим (Codex, Claude Code) файлом .md; выбор ИИ в настройках.', 'Экспорт в Markdown. ChatGPT целиком, в том числе в режимах Work и Codex.', 'Perplexity без повторяющихся ответов.', 'Copilot на новом сайте, в том числе с длинными чатами.', 'Артефакты Claude в печати.', 'Работает с любым ИИ и любым сайтом, на 15 языках.'), 'ja': ('バージョン履歴', 'チャットを .md ファイルとして別の AI や別のモード（Codex、Claude Code）に渡せるように。AI はオプションで選択。', 'Markdown へのエクスポート。ChatGPT は Work・Codex モードでも全体を取得。', 'Perplexity で回答が重複しないように。', 'Copilot の新しいサイトと長いチャットに対応。', 'Claude のアーティファクトを含めるように。', 'あらゆる AI とウェブサイトに対応、15 言語。'), 'ko': ('버전 기록', '채팅을 .md 파일로 다른 AI나 다른 모드(Codex, Claude Code)에 넘기기. AI는 옵션에서 선택.', 'Markdown 내보내기. ChatGPT는 Work·Codex 모드에서도 전체 대화.', 'Perplexity 답변 중복 해결.', 'Copilot 새 사이트와 긴 채팅 지원.', 'Claude 아티팩트 포함.', '모든 AI와 웹사이트 지원, 15개 언어.'), 'zh_CN': ('版本历史', '以 .md 文件把聊天交给另一个 AI 或其他模式（Codex、Claude Code）；在选项中选择你的 AI。', '导出为 Markdown。ChatGPT 在 Work 和 Codex 模式下也能完整导出。', 'Perplexity 不再重复回答。', '支持 Copilot 新网站和长对话。', '包含 Claude 的工件。', '适用于任何 AI 和任何网站，支持 15 种语言。'), 'zh_TW': ('版本歷史', '以 .md 檔案把聊天交給另一個 AI 或其他模式（Codex、Claude Code）；在選項中選擇你的 AI。', '匯出為 Markdown。ChatGPT 在 Work 和 Codex 模式下也能完整匯出。', 'Perplexity 不再重複回答。', '支援 Copilot 新網站和長對話。', '包含 Claude 的成品。', '適用於任何 AI 和任何網站，支援 15 種語言。')}
for _lang, _t in HISTORY.items():
    L[_lang].update(zip(['historyTitle', 'history220', 'history213', 'history212', 'history211', 'history210', 'history200'], _t))

# Historial, versiones 2.2.x posteriores a la 2.2.0 (2.2.12, 2.2.11, 2.2.10, 2.2.9, 2.2.7, 2.2.6, 2.2.5)
HISTORY_22 = {
  'es': ('Donar, compartir y colaborar, a la vista en la bienvenida y en las novedades.', 'Barra de la vista más ordenada, con los ajustes en «Opciones».', 'Índice con enlaces en la vista, el PDF y el .md.', 'Botón «Compártela» para recomendar la extensión.', 'Hilos de los proyectos de Claude Code y otras ramas del chat.', 'Imágenes de ChatGPT en el PDF y descarga en .zip.', 'Nuevo nombre, IA → PDF · MD · IA, y panel lateral con «Mis IAs».'),
  'en': ('Donate, share and contribute, easy to find in the welcome and the what’s-new page.', 'Tidier toolbar, with the settings under “Options”.', 'Clickable table of contents in the view, the PDF and the .md.', '“Share it” button to recommend the extension.', 'Claude Code project threads and other branches of the chat.', 'ChatGPT images in the PDF and .zip download.', 'New name, AI → PDF · MD · AI, and a side panel with “My AIs”.'),
  'fr': ('Don, partage et contribution bien visibles dans l’accueil et les nouveautés.', 'Barre plus claire, avec les réglages dans « Options ».', 'Sommaire cliquable dans la vue, le PDF et le .md.', 'Bouton « Partagez-la » pour recommander l’extension.', 'Fils des projets Claude Code et autres branches du chat.', 'Images de ChatGPT dans le PDF et téléchargement en .zip.', 'Nouveau nom, IA → PDF · MD · IA, et panneau latéral « Mes IA ».'),
  'de': ('Spenden, Teilen und Mitmachen gut sichtbar in Begrüßung und Neuigkeiten.', 'Aufgeräumte Leiste, mit den Einstellungen unter „Optionen“.', 'Anklickbares Inhaltsverzeichnis in Ansicht, PDF und .md.', 'Schaltfläche „Teilen“, um die Erweiterung zu empfehlen.', 'Threads von Claude-Code-Projekten und andere Zweige des Chats.', 'Bilder aus ChatGPT im PDF und Download als .zip.', 'Neuer Name, KI → PDF · MD · KI, und Seitenleiste mit „Meine KIs“.'),
  'it': ('Donare, condividere e contribuire ben visibili nel benvenuto e nelle novità.', 'Barra più ordinata, con le impostazioni in «Opzioni».', 'Indice cliccabile nella vista, nel PDF e nel .md.', 'Pulsante «Condividila» per consigliare l’estensione.', 'Thread dei progetti di Claude Code e altri rami della chat.', 'Immagini di ChatGPT nel PDF e download in .zip.', 'Nuovo nome, IA → PDF · MD · IA, e pannello laterale «Le mie IA».'),
  'pt_BR': ('Doar, compartilhar e colaborar em destaque nas boas-vindas e nas novidades.', 'Barra mais organizada, com os ajustes em “Opções”.', 'Índice clicável na visualização, no PDF e no .md.', 'Botão «Compartilhe» para recomendar a extensão.', 'Threads dos projetos do Claude Code e outros ramos do chat.', 'Imagens do ChatGPT no PDF e download em .zip.', 'Novo nome, IA → PDF · MD · IA, e painel lateral “Minhas IAs”.'),
  'pt_PT': ('Doar, partilhar e colaborar em destaque nas boas-vindas e nas novidades.', 'Barra mais arrumada, com as definições em «Opções».', 'Índice clicável na vista, no PDF e no .md.', 'Botão «Partilhe» para recomendar a extensão.', 'Threads dos projetos do Claude Code e outros ramos do chat.', 'Imagens do ChatGPT no PDF e transferência em .zip.', 'Novo nome, IA → PDF · MD · IA, e painel lateral “As minhas IAs”.'),
  'nl': ('Doneren, delen en meewerken goed zichtbaar in het welkom en het nieuws.', 'Overzichtelijkere werkbalk, met de instellingen onder ‘Opties’.', 'Klikbare inhoudsopgave in de weergave, de pdf en de .md.', 'Knop ‘Delen’ om de extensie aan te raden.', 'Threads van Claude Code-projecten en andere vertakkingen van de chat.', 'Afbeeldingen uit ChatGPT in de pdf en download als .zip.', 'Nieuwe naam, AI → PDF · MD · AI, en zijpaneel met ‘Mijn AI’s’.'),
  'pl': ('Darowizna, udostępnianie i współpraca widoczne w powitaniu i nowościach.', 'Uporządkowany pasek, z ustawieniami w „Opcje”.', 'Klikalny spis treści w widoku, PDF i .md.', 'Przycisk „Udostępnij”, by polecić rozszerzenie.', 'Wątki projektów Claude Code i inne gałęzie czatu.', 'Obrazy z ChatGPT w PDF i pobieranie .zip.', 'Nowa nazwa, AI → PDF · MD · AI, i panel boczny „Moje AI”.'),
  'tr': ('Bağış, paylaşım ve katkı karşılama ve yenilikler sayfasında göz önünde.', 'Daha düzenli çubuk, ayarlar «Seçenekler» altında.', 'Görünümde, PDF’de ve .md’de tıklanabilir içindekiler.', 'Uzantıyı önermek için «Paylaş» düğmesi.', 'Claude Code projelerinin başlıkları ve sohbetin diğer dalları.', 'PDF’de ChatGPT görselleri ve .zip indirme.', 'Yeni ad, YZ → PDF · MD · YZ, ve “Yapay zekâlarım” yan paneli.'),
  'ru': ('Пожертвовать, поделиться и помочь — на виду в приветствии и новостях.', 'Более аккуратная панель, настройки в меню «Настройки».', 'Кликабельное оглавление в просмотре, PDF и .md.', 'Кнопка «Поделиться», чтобы порекомендовать расширение.', 'Ветки обсуждения проектов Claude Code и другие ветки чата.', 'Изображения из ChatGPT в PDF и скачивание .zip.', 'Новое название, ИИ → PDF · MD · ИИ, и боковая панель «Мои ИИ».'),
  'ja': ('寄付・シェア・協力を、ようこそ画面と新機能ページで見つけやすく。', 'ツールバーを整理し、設定を「オプション」にまとめました。', '表示・PDF・.md にクリックできる目次。', '拡張機能をすすめる「シェアする」ボタン。', 'Claude Code プロジェクトのスレッドとチャットのほかの分岐。', 'PDF に ChatGPT の画像、.zip ダウンロード。', '新しい名前 AI → PDF · MD · AI と「マイ AI」のサイドパネル。'),
  'ko': ('후원, 공유, 참여를 환영 화면과 새 소식에서 바로 볼 수 있어요.', '설정을 "옵션"에 모아 더 깔끔해진 도구 모음.', '보기, PDF, .md에 클릭할 수 있는 목차.', '확장 프로그램을 추천하는 "공유하기" 버튼.', 'Claude Code 프로젝트 스레드와 채팅의 다른 분기.', 'PDF에 ChatGPT 이미지, .zip 다운로드.', '새 이름 AI → PDF · MD · AI와 "내 AI" 사이드 패널.'),
  'zh_CN': ('捐赠、分享和参与，在欢迎页和新功能页一眼可见。', '更整洁的工具栏，设置收进“选项”。', '视图、PDF 和 .md 中的可点击目录。', '用于推荐扩展的“分享”按钮。', 'Claude Code 项目的线程和聊天的其他分支。', 'PDF 中包含 ChatGPT 图片，支持下载 .zip。', '新名称 AI → PDF · MD · AI，以及“我的 AI”侧边栏。'),
  'zh_TW': ('捐款、分享和參與，在歡迎頁和新功能頁一眼可見。', '更整齊的工具列，設定收進「選項」。', '檢視、PDF 和 .md 中可點選的目錄。', '用來推薦擴充功能的「分享」按鈕。', 'Claude Code 專案的討論串和聊天的其他分支。', 'PDF 中包含 ChatGPT 圖片，支援下載 .zip。', '新名稱 AI → PDF · MD · AI，以及「我的 AI」側邊欄。'),
}
for _lang, _t in HISTORY_22.items():
    L[_lang].update(zip(['history2212', 'history2211', 'history2210', 'history229', 'history227', 'history226', 'history225'], _t))

# Bienvenida en pantallas: navegación y pantalla final (donación)
WIZARD = {'es': ('Atrás', 'Siguiente', 'Finalizar', '¡Todo listo!', 'Ya puedes guardar en PDF o Markdown cualquier chat, o pasarlo a otra IA.'), 'en': ('Back', 'Next', 'Finish', 'All set!', 'You can now save any chat as PDF or Markdown, or pass it to another AI.'), 'fr': ('Retour', 'Suivant', 'Terminer', 'Tout est prêt !', 'Vous pouvez maintenant enregistrer n’importe quel chat en PDF ou en Markdown, ou le passer à une autre IA.'), 'de': ('Zurück', 'Weiter', 'Fertig', 'Alles bereit!', 'Du kannst jetzt jeden Chat als PDF oder Markdown speichern oder an eine andere KI weitergeben.'), 'it': ('Indietro', 'Avanti', 'Fine', 'Tutto pronto!', 'Ora puoi salvare qualsiasi chat in PDF o Markdown, o passarla a un’altra IA.'), 'pt_BR': ('Voltar', 'Próximo', 'Concluir', 'Tudo pronto!', 'Agora você pode salvar qualquer chat em PDF ou Markdown, ou passá-lo para outra IA.'), 'pt_PT': ('Voltar', 'Seguinte', 'Concluir', 'Tudo pronto!', 'Já pode guardar qualquer chat em PDF ou Markdown, ou passá-lo para outra IA.'), 'nl': ('Terug', 'Volgende', 'Voltooien', 'Helemaal klaar!', 'Je kunt nu elke chat als PDF of Markdown bewaren, of doorgeven aan een andere AI.'), 'pl': ('Wstecz', 'Dalej', 'Zakończ', 'Gotowe!', 'Teraz możesz zapisać dowolny czat jako PDF lub Markdown albo przekazać go innej AI.'), 'tr': ('Geri', 'İleri', 'Bitir', 'Her şey hazır!', 'Artık her sohbeti PDF veya Markdown olarak kaydedebilir ya da başka bir yapay zekâya aktarabilirsin.'), 'ru': ('Назад', 'Далее', 'Готово', 'Всё готово!', 'Теперь можно сохранить любой чат в PDF или Markdown или передать его другому ИИ.'), 'ja': ('戻る', '次へ', '完了', '準備完了！', 'どのチャットも PDF や Markdown で保存したり、別の AI に渡したりできます。'), 'ko': ('이전', '다음', '완료', '모두 준비됐어요!', '이제 어떤 채팅이든 PDF나 Markdown으로 저장하거나 다른 AI로 넘길 수 있습니다.'), 'zh_CN': ('上一步', '下一步', '完成', '一切就绪！', '现在你可以把任何聊天保存为 PDF 或 Markdown，或交给另一个 AI。'), 'zh_TW': ('上一步', '下一步', '完成', '一切就緒！', '現在你可以把任何聊天儲存為 PDF 或 Markdown，或交給另一個 AI。')}
for _lang, _t in WIZARD.items():
    L[_lang].update(zip(['navBack', 'navNext', 'navFinish', 'doneTitle', 'doneLead'], _t))

# Bienvenida, paso 1: señal hacia el menú de extensiones y aviso de fijada
PIN = {'es': ('Aquí arriba: la pieza de puzle', '¡Hecho! La extensión ya está fijada en la barra.'), 'en': ('Up here: the puzzle piece', 'Done! The extension is pinned to the toolbar.'), 'fr': ('Ici, en haut : la pièce de puzzle', 'C’est fait ! L’extension est épinglée à la barre.'), 'de': ('Hier oben: das Puzzleteil', 'Erledigt! Die Erweiterung ist an die Leiste angepinnt.'), 'it': ('Qui in alto: il pezzo di puzzle', 'Fatto! L’estensione è fissata nella barra.'), 'pt_BR': ('Aqui em cima: a peça de quebra-cabeça', 'Pronto! A extensão está fixada na barra.'), 'pt_PT': ('Aqui em cima: a peça de puzzle', 'Feito! A extensão está fixada na barra.'), 'nl': ('Hierboven: het puzzelstukje', 'Klaar! De extensie is vastgezet in de werkbalk.'), 'pl': ('Tutaj u góry: kawałek puzzli', 'Gotowe! Rozszerzenie jest przypięte do paska.'), 'tr': ('Burada, yukarıda: yapboz parçası', 'Tamam! Uzantı araç çubuğuna sabitlendi.'), 'ru': ('Здесь, наверху: значок пазла', 'Готово! Расширение закреплено на панели.'), 'ja': ('この上：パズルのアイコン', '完了！拡張機能がツールバーに固定されました。'), 'ko': ('여기 위: 퍼즐 조각 아이콘', '완료! 확장 프로그램이 툴바에 고정되었습니다.'), 'zh_CN': ('在这里上方：拼图图标', '完成！扩展程序已固定到工具栏。'), 'zh_TW': ('就在這上方：拼圖圖示', '完成！擴充功能已固定到工具列。')}
for _lang, _t in PIN.items():
    L[_lang].update(zip(['pinHint', 'pinDone'], _t))

# Panel lateral: al pulsar el icono en una página que Chrome protege
PANEL = {'es': 'Chrome no deja leer esta página a las extensiones (sus propias páginas, las de extensiones y la tienda). Abre una conversación con una IA y vuelve a pulsar el icono. Mientras, aquí puedes elegir tus IAs.', 'en': "Chrome doesn't let extensions read this page (its own pages, extension pages and the store). Open a conversation with an AI and click the icon again. Meanwhile, you can choose your AIs here.", 'fr': 'Chrome ne laisse pas les extensions lire cette page (ses propres pages, celles des extensions et la boutique). Ouvrez une conversation avec une IA et cliquez de nouveau sur l’icône. En attendant, vous pouvez choisir vos IA ici.', 'de': 'Chrome lässt Erweiterungen diese Seite nicht lesen (eigene Seiten, Erweiterungsseiten und der Store). Öffne ein Gespräch mit einer KI und klicke erneut auf das Symbol. Hier kannst du inzwischen deine KIs wählen.', 'it': 'Chrome non permette alle estensioni di leggere questa pagina (le sue pagine, quelle delle estensioni e lo store). Apri una conversazione con un’IA e premi di nuovo l’icona. Intanto qui puoi scegliere le tue IA.', 'pt_BR': 'O Chrome não deixa as extensões lerem esta página (as páginas dele, as de extensões e a loja). Abra uma conversa com uma IA e clique de novo no ícone. Enquanto isso, aqui você pode escolher suas IAs.', 'pt_PT': 'O Chrome não deixa as extensões lerem esta página (as páginas dele, as de extensões e a loja). Abra uma conversa com uma IA e clique de novo no ícone. Entretanto, aqui pode escolher as suas IAs.', 'nl': 'Chrome laat extensies deze pagina niet lezen (eigen pagina’s, extensiepagina’s en de winkel). Open een gesprek met een AI en klik opnieuw op het pictogram. Intussen kun je hier je AI’s kiezen.', 'pl': 'Chrome nie pozwala rozszerzeniom czytać tej strony (własnych stron, stron rozszerzeń i sklepu). Otwórz rozmowę z AI i kliknij ikonę ponownie. W międzyczasie możesz tu wybrać swoje AI.', 'tr': 'Chrome bu sayfayı uzantıların okumasına izin vermez (kendi sayfaları, uzantı sayfaları ve mağaza). Bir yapay zekâ sohbeti aç ve simgeye yeniden tıkla. Bu arada yapay zekâlarını burada seçebilirsin.', 'ru': 'Chrome не позволяет расширениям читать эту страницу (свои страницы, страницы расширений и магазин). Откройте разговор с ИИ и снова нажмите на значок. А пока здесь можно выбрать свои ИИ.', 'ja': 'Chrome は拡張機能にこのページ（Chrome 自体のページ、拡張機能のページ、ストア）の読み取りを許可していません。AI との会話を開いて、もう一度アイコンを押してください。その間に、ここで AI を選べます。', 'ko': 'Chrome은 확장 프로그램이 이 페이지(Chrome 자체 페이지, 확장 프로그램 페이지, 스토어)를 읽지 못하게 합니다. AI와의 대화를 열고 아이콘을 다시 누르세요. 그동안 여기서 AI를 선택할 수 있습니다.', 'zh_CN': 'Chrome 不允许扩展程序读取此页面（Chrome 自身的页面、扩展程序页面和应用店）。请打开与 AI 的对话，再点击图标。在此期间，你可以在这里选择你的 AI。', 'zh_TW': 'Chrome 不允許擴充功能讀取此頁面（Chrome 自身的頁面、擴充功能頁面和商店）。請開啟與 AI 的對話，再點選圖示。在此期間，你可以在這裡選擇你的 AI。'}
for _lang, _t in PANEL.items():
    L[_lang]['panelNote'] = _t

# «Mis IAs»: aviso del diálogo de permisos de Chrome (resalta «Denegar»)
PERM_NOTE = {
  'es': 'Al marcar una IA, Chrome te preguntará si la extensión puede «leer y modificar tus datos» en esa web. Pulsa «Permitir»: Chrome deja resaltado «Denegar», pero sin el permiso no aparece el botón «Pegar aquí el chat» (solo queda el Ctrl+V). La extensión solo usa la web cuando pulsas un botón «Pasar a».',
  'en': 'When you tick an AI, Chrome will ask whether the extension can “read and change your data” on that site. Click “Allow”: Chrome highlights “Deny”, but without the permission the “Paste chat here” button won’t appear (only Ctrl+V is left). The extension only uses the site when you click a “Send to” button.',
  'fr': 'Quand vous cochez une IA, Chrome demande si l’extension peut « lire et modifier vos données » sur ce site. Cliquez sur « Autoriser » : Chrome met « Refuser » en avant, mais sans l’autorisation le bouton « Coller le chat ici » n’apparaît pas (il reste Ctrl+V). L’extension n’utilise le site que lorsque vous cliquez sur « Envoyer à ».',
  'de': 'Wenn du eine KI anhakst, fragt Chrome, ob die Erweiterung „deine Daten auf dieser Website lesen und ändern“ darf. Klicke auf „Zulassen“: Chrome hebt „Ablehnen“ hervor, aber ohne die Berechtigung erscheint die Schaltfläche „Chat hier einfügen“ nicht (es bleibt Strg+V). Die Erweiterung nutzt die Website nur, wenn du auf „Senden an“ klickst.',
  'it': 'Quando selezioni un’IA, Chrome chiede se l’estensione può «leggere e modificare i tuoi dati» su quel sito. Premi «Consenti»: Chrome evidenzia «Nega», ma senza il permesso il pulsante «Incolla qui la chat» non compare (resta Ctrl+V). L’estensione usa il sito solo quando premi un pulsante «Invia a».',
  'pt_BR': 'Ao marcar uma IA, o Chrome vai perguntar se a extensão pode “ler e alterar seus dados” nesse site. Clique em “Permitir”: o Chrome deixa “Negar” em destaque, mas sem a permissão o botão “Colar o chat aqui” não aparece (fica só o Ctrl+V). A extensão só usa o site quando você clica em “Enviar para”.',
  'pt_PT': 'Ao marcar uma IA, o Chrome vai perguntar se a extensão pode “ler e alterar os seus dados” nesse site. Clique em “Permitir”: o Chrome deixa “Recusar” em destaque, mas sem a permissão o botão “Colar o chat aqui” não aparece (fica só o Ctrl+V). A extensão só usa o site quando clica em “Enviar para”.',
  'nl': 'Als je een AI aanvinkt, vraagt Chrome of de extensie ‘je gegevens op die site mag lezen en wijzigen’. Klik op ‘Toestaan’: Chrome markeert ‘Weigeren’, maar zonder toestemming verschijnt de knop ‘Chat hier plakken’ niet (alleen Ctrl+V blijft). De extensie gebruikt de site alleen als je op ‘Sturen naar’ klikt.',
  'pl': 'Gdy zaznaczysz AI, Chrome zapyta, czy rozszerzenie może „odczytywać i zmieniać Twoje dane” na tej stronie. Kliknij „Zezwól”: Chrome wyróżnia „Odmów”, ale bez uprawnienia nie pojawi się przycisk „Wklej tu czat” (zostaje Ctrl+V). Rozszerzenie używa strony tylko po kliknięciu „Wyślij do”.',
  'tr': 'Bir yapay zekâyı işaretlediğinde Chrome, uzantının o sitede “verilerini okuyup değiştirebilmesine” izin verip vermediğini sorar. “İzin ver”e tıkla: Chrome “Reddet”i öne çıkarır, ama izin olmadan “Sohbeti buraya yapıştır” düğmesi görünmez (yalnızca Ctrl+V kalır). Uzantı siteyi yalnızca “Gönder” düğmesine bastığında kullanır.',
  'ru': 'Когда вы отмечаете ИИ, Chrome спросит, может ли расширение «просматривать и изменять ваши данные» на этом сайте. Нажмите «Разрешить»: Chrome выделяет «Отклонить», но без разрешения кнопка «Вставить чат сюда» не появится (останется Ctrl+V). Расширение использует сайт, только когда вы нажимаете «Передать в».',
  'ja': 'AI にチェックを入れると、Chrome がそのサイトで拡張機能が「データの読み取りと変更」をしてよいか尋ねます。「許可」を押してください。Chrome は「拒否」を強調表示しますが、許可しないと「ここにチャットを貼り付け」ボタンは表示されません（Ctrl+V のみ）。拡張機能がサイトを使うのは「送信先」ボタンを押したときだけです。',
  'ko': 'AI를 선택하면 Chrome이 확장 프로그램이 해당 사이트에서 "데이터를 읽고 변경"해도 되는지 묻습니다. "허용"을 누르세요. Chrome은 "거부"를 강조하지만, 권한이 없으면 "여기에 채팅 붙여넣기" 버튼이 나타나지 않습니다(Ctrl+V만 가능). 확장 프로그램은 "보내기" 버튼을 누를 때만 사이트를 사용합니다.',
  'zh_CN': '勾选某个 AI 时，Chrome 会询问是否允许扩展程序“读取和更改你在该网站上的数据”。请点击“允许”：Chrome 会突出显示“拒绝”，但没有该权限，“在此粘贴聊天”按钮就不会出现（只能用 Ctrl+V）。扩展程序只在你点击“发送到”按钮时使用该网站。',
  'zh_TW': '勾選某個 AI 時，Chrome 會詢問是否允許擴充功能「讀取及變更你在該網站上的資料」。請點選「允許」：Chrome 會突顯「拒絕」，但沒有這項權限，「在此貼上聊天」按鈕就不會出現（只能用 Ctrl+V）。擴充功能只在你點選「傳送到」按鈕時使用該網站。',
}
for _lang, _t in PERM_NOTE.items():
    L[_lang]['permNote'] = _t

# Bienvenida (2.2.4): paso 2 = «Mis IAs» (se puede abrir con el icono: panel lateral)
# y el paso de guardar menciona «Pasar a». Sustituye el título step4Title.
WELCOME_224 = {
  'es': ('Configura las IAs que usas', '¿Más cómodo? Pulsa ahora el icono de la extensión en la barra: se abre el panel lateral con «Mis IAs».', 'O pásalo a otra IA con los botones de <strong>Pasar a</strong>.'),
  'en': ('Set up the AIs you use', 'Prefer it? Click the extension icon in the toolbar now: the side panel opens with “My AIs”.', 'Or pass it to another AI with the <strong>Send to</strong> buttons.'),
  'fr': ('Configurez les IA que vous utilisez', 'Plus pratique ? Cliquez maintenant sur l’icône de l’extension dans la barre : le panneau latéral s’ouvre avec « Mes IA ».', 'Ou passez-le à une autre IA avec les boutons <strong>Envoyer à</strong>.'),
  'de': ('Richte deine KIs ein', 'Bequemer? Klicke jetzt auf das Erweiterungssymbol in der Leiste: Die Seitenleiste öffnet sich mit „Meine KIs“.', 'Oder gib ihn mit den Schaltflächen <strong>Senden an</strong> an eine andere KI weiter.'),
  'it': ('Configura le IA che usi', 'Più comodo? Premi ora l’icona dell’estensione nella barra: si apre il pannello laterale con «Le mie IA».', 'Oppure passala a un’altra IA con i pulsanti <strong>Invia a</strong>.'),
  'pt_BR': ('Configure as IAs que você usa', 'Mais prático? Clique agora no ícone da extensão na barra: o painel lateral abre com “Minhas IAs”.', 'Ou passe-o para outra IA com os botões <strong>Enviar para</strong>.'),
  'pt_PT': ('Configure as IAs que utiliza', 'Mais prático? Clique agora no ícone da extensão na barra: o painel lateral abre com “As minhas IAs”.', 'Ou passe-o para outra IA com os botões <strong>Enviar para</strong>.'),
  'nl': ('Stel de AI’s in die je gebruikt', 'Makkelijker? Klik nu op het extensiepictogram in de balk: het zijpaneel opent met ‘Mijn AI’s’.', 'Of geef hem door aan een andere AI met de knoppen <strong>Sturen naar</strong>.'),
  'pl': ('Skonfiguruj AI, z których korzystasz', 'Wygodniej? Kliknij teraz ikonę rozszerzenia na pasku: otworzy się panel boczny z „Moje AI”.', 'Albo przekaż go innej AI przyciskami <strong>Wyślij do</strong>.'),
  'tr': ('Kullandığın yapay zekâları ayarla', 'Daha kolay mı? Şimdi araç çubuğundaki uzantı simgesine tıkla: “Yapay zekâlarım” ile yan panel açılır.', 'Ya da <strong>Gönder</strong> düğmeleriyle başka bir yapay zekâya aktar.'),
  'ru': ('Настройте свои ИИ', 'Так удобнее? Нажмите сейчас на значок расширения на панели: откроется боковая панель «Мои ИИ».', 'Или передайте его другому ИИ кнопками <strong>Передать в</strong>.'),
  'ja': ('使う AI を設定', 'こちらが便利なら：今ツールバーの拡張機能アイコンを押すと、「マイ AI」のサイドパネルが開きます。', 'または <strong>送信先</strong> ボタンで別の AI に渡します。'),
  'ko': ('사용하는 AI 설정', '더 편하게 하려면: 지금 도구 모음의 확장 프로그램 아이콘을 누르면 "내 AI" 사이드 패널이 열립니다.', '또는 <strong>보내기</strong> 버튼으로 다른 AI에 넘기세요.'),
  'zh_CN': ('设置你使用的 AI', '更方便的方式：现在点击工具栏上的扩展程序图标，侧边栏会打开“我的 AI”。', '或者用<strong>发送到</strong>按钮交给另一个 AI。'),
  'zh_TW': ('設定你使用的 AI', '更方便的方式：現在點選工具列上的擴充功能圖示，側邊欄會開啟「我的 AI」。', '或者用<strong>傳送到</strong>按鈕交給另一個 AI。'),
}
for _lang, (_a, _b, _c) in WELCOME_224.items():
    L[_lang]['step4Title'] = _a
    L[_lang]['step3Send'] = _c

# Paso 2 de la bienvenida: abrir el panel lateral y «Confirmar»
AIS_PANEL = {'es': ('Pulsa el botón: se abre el panel lateral con tus IAs. Márcalas y pulsa «Confirmar» para seguir. El panel también se abre con el icono de la extensión.', 'Abrir el panel de IAs', 'O elígelas aquí', 'Confirmar'), 'en': ('Click the button: the side panel opens with your AIs. Tick them and click “Confirm” to continue. The panel also opens from the extension icon.', 'Open the AI panel', 'Or choose them here', 'Confirm'), 'fr': ('Cliquez sur le bouton : le panneau latéral s’ouvre avec vos IA. Cochez-les et cliquez sur « Confirmer » pour continuer. Le panneau s’ouvre aussi avec l’icône de l’extension.', 'Ouvrir le panneau des IA', 'Ou choisissez-les ici', 'Confirmer'), 'de': ('Klicke auf die Schaltfläche: Die Seitenleiste öffnet sich mit deinen KIs. Hake sie an und klicke auf „Bestätigen“, um weiterzumachen. Die Leiste öffnet sich auch über das Erweiterungssymbol.', 'KI-Leiste öffnen', 'Oder hier auswählen', 'Bestätigen'), 'it': ('Premi il pulsante: si apre il pannello laterale con le tue IA. Selezionale e premi «Conferma» per continuare. Il pannello si apre anche con l’icona dell’estensione.', 'Apri il pannello delle IA', 'Oppure sceglile qui', 'Conferma'), 'pt_BR': ('Clique no botão: o painel lateral abre com suas IAs. Marque-as e clique em “Confirmar” para continuar. O painel também abre pelo ícone da extensão.', 'Abrir o painel de IAs', 'Ou escolha-as aqui', 'Confirmar'), 'pt_PT': ('Clique no botão: o painel lateral abre com as suas IAs. Assinale-as e clique em “Confirmar” para continuar. O painel também abre pelo ícone da extensão.', 'Abrir o painel de IAs', 'Ou escolha-as aqui', 'Confirmar'), 'nl': ('Klik op de knop: het zijpaneel opent met je AI’s. Vink ze aan en klik op ‘Bevestigen’ om verder te gaan. Het paneel opent ook via het extensiepictogram.', 'AI-paneel openen', 'Of kies ze hier', 'Bevestigen'), 'pl': ('Kliknij przycisk: otworzy się panel boczny z Twoimi AI. Zaznacz je i kliknij „Potwierdź”, aby przejść dalej. Panel otwiera też ikona rozszerzenia.', 'Otwórz panel AI', 'Albo wybierz je tutaj', 'Potwierdź'), 'tr': ('Düğmeye tıkla: yapay zekâlarınla yan panel açılır. Onları işaretle ve devam etmek için “Onayla”ya tıkla. Panel uzantı simgesiyle de açılır.', 'Yapay zekâ panelini aç', 'Ya da burada seç', 'Onayla'), 'ru': ('Нажмите кнопку: откроется боковая панель с вашими ИИ. Отметьте их и нажмите «Подтвердить», чтобы продолжить. Панель также открывается значком расширения.', 'Открыть панель ИИ', 'Или выберите здесь', 'Подтвердить'), 'ja': ('ボタンを押すと、AI のサイドパネルが開きます。チェックを入れて「確定」を押すと次に進みます。パネルは拡張機能のアイコンからも開けます。', 'AI パネルを開く', 'またはここで選択', '確定'), 'ko': ('버튼을 누르면 AI 사이드 패널이 열립니다. 선택한 뒤 "확인"을 누르면 다음으로 넘어갑니다. 패널은 확장 프로그램 아이콘으로도 열 수 있습니다.', 'AI 패널 열기', '또는 여기에서 선택', '확인'), 'zh_CN': ('点击按钮：侧边栏会打开你的 AI 列表。勾选后点击“确认”继续。也可以点击扩展程序图标打开侧边栏。', '打开 AI 面板', '或者在这里选择', '确认'), 'zh_TW': ('點選按鈕：側邊欄會開啟你的 AI 清單。勾選後點選「確認」繼續。也可以點選擴充功能圖示開啟側邊欄。', '開啟 AI 面板', '或者在這裡選擇', '確認')}
for _lang, (_a, _b, _c, _d) in AIS_PANEL.items():
    L[_lang]['stepAisPanel'] = _a
    L[_lang]['openAisPanel'] = _b
    L[_lang]['aisHere'] = _c
    L[_lang]['panelDone'] = _d

# Bienvenida, paso 3: el nombre de la IA se escribe solo ({ai} = texto animado)
STEP2_TYPING = {'es': 'Abre tu chat en {ai} y pulsa el icono', 'en': 'Open your chat in {ai} and click the icon', 'fr': 'Ouvrez votre chat dans {ai} et cliquez sur l’icône', 'de': 'Öffne deinen Chat in {ai} und klicke auf das Symbol', 'it': 'Apri la tua chat in {ai} e premi l’icona', 'pt_BR': 'Abra seu chat no {ai} e clique no ícone', 'pt_PT': 'Abra o seu chat no {ai} e clique no ícone', 'nl': 'Open je chat in {ai} en klik op het pictogram', 'pl': 'Otwórz czat w {ai} i kliknij ikonę', 'tr': '{ai} sohbetini aç ve simgeye tıkla', 'ru': 'Откройте чат в {ai} и нажмите значок', 'ja': '{ai} でチャットを開いてアイコンを押す', 'ko': '{ai}에서 채팅을 열고 아이콘 누르기', 'zh_CN': '在 {ai} 中打开聊天并点击图标', 'zh_TW': '在 {ai} 中開啟聊天並點選圖示'}
for _lang, _t in STEP2_TYPING.items():
    L[_lang]['step2Typing'] = _t

# Bienvenida: título del bloque de privacidad
PRIVACY_TITLE = {'es': 'Tu privacidad', 'en': 'Your privacy', 'fr': 'Votre vie privée', 'de': 'Deine Privatsphäre', 'it': 'La tua privacy', 'pt_BR': 'Sua privacidade', 'pt_PT': 'A sua privacidade', 'nl': 'Je privacy', 'pl': 'Twoja prywatność', 'tr': 'Gizliliğin', 'ru': 'Ваша конфиденциальность', 'ja': 'プライバシー', 'ko': '개인정보 보호', 'zh_CN': '你的隐私', 'zh_TW': '你的隱私'}
for _lang, _t in PRIVACY_TITLE.items():
    L[_lang]['privacyTitle'] = _t

# Vista de impresión: «Más extensiones» en la línea de ayuda y «Apoya el
# proyecto» bajo el botón de imprimir (las dos mitades de moreLink)
for _d in L.values():
    _more, _support = _d['moreLink'].split(' · ')
    _d.update(moreExtensions=_more, supportProject=_support.replace('♥', '').strip())

# Página de novedades al actualizar: textos y notas por versión en tools/news.py
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import news
KEYS += news.KEYS
for _lang in L:
    L[_lang].update(news.messages(_lang))

def build(root):
    errors = news.check()
    for lang, d in L.items():
        missing = [k for k in KEYS if k not in d]
        extra = [k for k in d if k not in KEYS]
        if missing or extra:
            errors.append(f'{lang}: faltan {missing} sobran {extra}')
        if len(d['extName']) > 75: errors.append(f'{lang}: extName > 75')
        if len(d['extDescription']) > 132: errors.append(f'{lang}: extDescription {len(d["extDescription"])} > 132')
        if '$COUNT$' not in d['messagesCount']: errors.append(f'{lang}: messagesCount sin $COUNT$')
        if d['extShortName'] not in d['step1Text']: errors.append(f'{lang}: step1Text no cita el nombre corto')
        out = {}
        for k in KEYS:
            out[k] = {'message': d[k]}
            if k == 'messagesCount':
                out[k]['placeholders'] = {'count': {'content': '$1'}}
        os.makedirs(f'{root}/{lang}', exist_ok=True)
        with open(f'{root}/{lang}/messages.json', 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
    return errors


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    errs = build(os.path.join(here, '..', 'extension', '_locales'))
    print('\n'.join(errs) if errs else f'OK: {len(L)} idiomas, {len(KEYS)} textos cada uno')
