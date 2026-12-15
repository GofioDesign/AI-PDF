# Página de novedades (extension/whatsnew/): textos de la página y notas de
# cada versión en los 15 idiomas. locales.py los incluye en los messages.json.
#
# Cada versión nueva con cambios que el usuario note: añade su entrada al
# principio de NOTES (en los 15 idiomas). Una versión SIN entrada (un parche
# menor) no abre la página al actualizar.
# Al actualizar se muestran las notas de todas las versiones posteriores a la
# que tenía instalada, así quien salta varias versiones lo ve todo.

LANGS = ['es', 'en', 'fr', 'de', 'it', 'pt_BR', 'pt_PT', 'nl', 'pl', 'tr', 'ru', 'ja', 'ko', 'zh_CN', 'zh_TW']

# Textos de la página. {v} = número de versión.
#   newsKicker, newsLead, newsVersion, newsOff, newsAll
PAGE = {
  'es': ('Actualizada a la versión {v}', 'Esto es lo nuevo desde tu última versión:', 'Versión {v}',
         'No abrir esta página en las próximas actualizaciones', 'Todos los cambios en GitHub'),
  'en': ('Updated to version {v}', "Here's what's new since your last version:", 'Version {v}',
         "Don't open this page on future updates", 'All changes on GitHub'),
  'fr': ('Mise à jour vers la version {v}', 'Voici les nouveautés depuis votre dernière version :', 'Version {v}',
         'Ne plus ouvrir cette page lors des prochaines mises à jour', 'Toutes les modifications sur GitHub'),
  'de': ('Auf Version {v} aktualisiert', 'Das ist neu seit Ihrer letzten Version:', 'Version {v}',
         'Diese Seite bei künftigen Updates nicht mehr öffnen', 'Alle Änderungen auf GitHub'),
  'it': ('Aggiornata alla versione {v}', 'Ecco le novità rispetto alla tua ultima versione:', 'Versione {v}',
         'Non aprire questa pagina ai prossimi aggiornamenti', 'Tutte le modifiche su GitHub'),
  'pt_BR': ('Atualizada para a versão {v}', 'Veja o que há de novo desde a sua última versão:', 'Versão {v}',
            'Não abrir esta página nas próximas atualizações', 'Todas as mudanças no GitHub'),
  'pt_PT': ('Atualizada para a versão {v}', 'Veja o que há de novo desde a sua última versão:', 'Versão {v}',
            'Não abrir esta página nas próximas atualizações', 'Todas as alterações no GitHub'),
  'nl': ('Bijgewerkt naar versie {v}', 'Dit is er nieuw sinds je vorige versie:', 'Versie {v}',
         'Deze pagina niet meer openen bij volgende updates', 'Alle wijzigingen op GitHub'),
  'pl': ('Zaktualizowano do wersji {v}', 'Oto nowości od Twojej poprzedniej wersji:', 'Wersja {v}',
         'Nie otwieraj tej strony przy kolejnych aktualizacjach', 'Wszystkie zmiany na GitHubie'),
  'tr': ('{v} sürümüne güncellendi', 'Son sürümünüzden bu yana yenilikler:', 'Sürüm {v}',
         'Sonraki güncellemelerde bu sayfayı açma', "Tüm değişiklikler GitHub'da"),
  'ru': ('Обновлено до версии {v}', 'Вот что нового по сравнению с вашей прошлой версией:', 'Версия {v}',
         'Не открывать эту страницу при следующих обновлениях', 'Все изменения на GitHub'),
  'ja': ('バージョン {v} に更新しました', '前回のバージョンからの新機能と変更点：', 'バージョン {v}',
         '今後のアップデートではこのページを開かない', 'すべての変更履歴（GitHub）'),
  'ko': ('버전 {v}(으)로 업데이트됨', '이전 버전 이후 새로워진 점:', '버전 {v}',
         '다음 업데이트부터 이 페이지 열지 않기', 'GitHub에서 모든 변경 사항 보기'),
  'zh_CN': ('已更新到 {v} 版', '自你上次的版本以来的新内容：', '{v} 版',
            '以后更新时不再打开此页面', '在 GitHub 上查看所有更改'),
  'zh_TW': ('已更新至 {v} 版', '自你上次的版本以來的新內容：', '{v} 版',
            '之後更新時不再開啟此頁面', '在 GitHub 上查看所有變更'),
}

# Notas por versión, de la más nueva a la más antigua. Cada elemento de la
# lista es un punto; puede llevar <strong>.
NOTES = {
  '2.2.11': {
    'es': ['<strong>Barra renovada</strong>: las acciones, en una fila; las casillas de la vista, en «Opciones».'],
    'en': ['<strong>Redesigned toolbar</strong>: actions in one row, view settings under “Options”.'],
    'fr': ['<strong>Barre repensée</strong> : les actions sur une ligne, les réglages de la vue dans « Options ».'],
    'de': ['<strong>Neu gestaltete Leiste</strong>: Aktionen in einer Reihe, Ansichtseinstellungen unter „Optionen“.'],
    'it': ['<strong>Barra rinnovata</strong>: le azioni in una riga, le impostazioni della vista in «Opzioni».'],
    'pt_BR': ['<strong>Barra renovada</strong>: as ações numa linha, os ajustes da visualização em “Opções”.'],
    'pt_PT': ['<strong>Barra renovada</strong>: as ações numa linha, as definições da vista em «Opções».'],
    'nl': ['<strong>Vernieuwde werkbalk</strong>: acties op één rij, weergave-instellingen onder ‘Opties’.'],
    'pl': ['<strong>Nowy pasek</strong>: akcje w jednym rzędzie, ustawienia widoku w „Opcje”.'],
    'tr': ['<strong>Yenilenen çubuk</strong>: işlemler tek satırda, görünüm ayarları «Seçenekler» altında.'],
    'ru': ['<strong>Обновлённая панель</strong>: действия в одну строку, настройки вида в меню «Настройки».'],
    'ja': ['<strong>ツールバーを刷新</strong>：操作は 1 行に、表示の設定は「オプション」に。'],
    'ko': ['<strong>새로워진 도구 모음</strong>: 작업은 한 줄에, 보기 설정은 "옵션"에.'],
    'zh_CN': ['<strong>全新工具栏</strong>：操作排成一行，视图设置收进“选项”。'],
    'zh_TW': ['<strong>全新工具列</strong>：操作排成一列，檢視設定收進「選項」。'],
  },
  '2.2.10': {
    'es': ['<strong>Índice con enlaces</strong> al principio del PDF y del .md: salta a cada pregunta, hilo o rama. Se quita con la casilla «Índice».'],
    'en': ['<strong>Clickable table of contents</strong> at the top of the PDF and the .md: jump to each question, thread or branch. Turn it off with “Contents”.'],
    'fr': ['<strong>Sommaire cliquable</strong> en tête du PDF et du .md : allez à chaque question, fil ou branche. Désactivable avec « Sommaire ».'],
    'de': ['<strong>Anklickbares Inhaltsverzeichnis</strong> am Anfang von PDF und .md: zu jeder Frage, jedem Thread oder Zweig springen. Abschaltbar mit „Inhalt“.'],
    'it': ['<strong>Indice cliccabile</strong> all’inizio del PDF e del .md: vai a ogni domanda, thread o ramo. Si toglie con la casella «Indice».'],
    'pt_BR': ['<strong>Índice clicável</strong> no início do PDF e do .md: vá direto a cada pergunta, thread ou ramificação. Desative com «Índice».'],
    'pt_PT': ['<strong>Índice clicável</strong> no início do PDF e do .md: salte para cada pergunta, thread ou ramo. Desative com «Índice».'],
    'nl': ['<strong>Klikbare inhoudsopgave</strong> bovenaan de pdf en de .md: spring naar elke vraag, thread of vertakking. Uit te zetten met ‘Inhoud’.'],
    'pl': ['<strong>Klikalny spis treści</strong> na początku PDF i .md: przejdź do każdego pytania, wątku lub gałęzi. Wyłączysz go polem „Spis treści”.'],
    'tr': ['PDF ve .md başında <strong>tıklanabilir içindekiler</strong>: her soruya, başlığa veya dala atlayın. «İçindekiler» kutusuyla kapatılır.'],
    'ru': ['<strong>Кликабельное оглавление</strong> в начале PDF и .md: переход к любому вопросу, ветке обсуждения или ветке чата. Отключается флажком «Оглавление».'],
    'ja': ['PDF と .md の先頭に<strong>クリックできる目次</strong>。各質問・スレッド・ブランチへ移動できます。「目次」で非表示にできます。'],
    'ko': ['PDF와 .md 맨 앞에 <strong>클릭할 수 있는 목차</strong>: 각 질문, 스레드, 분기로 바로 이동합니다. "목차"로 끌 수 있습니다.'],
    'zh_CN': ['PDF 和 .md 开头新增<strong>可点击的目录</strong>：直接跳到每个问题、线程或分支。可用“目录”关闭。'],
    'zh_TW': ['PDF 和 .md 開頭新增<strong>可點選的目錄</strong>：直接跳到每個問題、討論串或分支。可用「目錄」關閉。'],
  },
  '2.2.9': {
    'es': ['Nuevo botón <strong>«Compártela»</strong> junto a «Apoya el proyecto»: envía la extensión por Mastodon, Bluesky, diaspora* o correo, o copia el enlace, a quien le pueda servir.'],
    'en': ['New <strong>“Share it”</strong> button next to “Support the project”: send the extension by Mastodon, Bluesky, diaspora* or email, or copy the link, to anyone who might find it useful.'],
    'fr': ['Nouveau bouton <strong>« Partagez-la »</strong> à côté de « Soutenir le projet » : envoyez l’extension par Mastodon, Bluesky, diaspora* ou e-mail, ou copiez le lien, à qui pourrait en avoir besoin.'],
    'de': ['Neue Schaltfläche <strong>„Teilen“</strong> neben „Projekt unterstützen“: Schicken Sie die Erweiterung per Mastodon, Bluesky, diaspora* oder E-Mail – oder kopieren Sie den Link – an alle, denen sie helfen kann.'],
    'it': ['Nuovo pulsante <strong>«Condividila»</strong> accanto a «Sostieni il progetto»: invia l’estensione via Mastodon, Bluesky, diaspora* o e-mail, o copia il link, a chi potrebbe servire.'],
    'pt_BR': ['Novo botão <strong>«Compartilhe»</strong> ao lado de «Apoie o projeto»: envie a extensão por Mastodon, Bluesky, diaspora* ou e-mail, ou copie o link, para quem possa achar útil.'],
    'pt_PT': ['Novo botão <strong>«Partilhe»</strong> ao lado de «Apoie o projeto»: envie a extensão por Mastodon, Bluesky, diaspora* ou e-mail, ou copie a ligação, a quem lhe possa dar jeito.'],
    'nl': ['Nieuwe knop <strong>‘Delen’</strong> naast ‘Steun het project’: stuur de extensie via Mastodon, Bluesky, diaspora* of e-mail, of kopieer de link, naar wie er iets aan heeft.'],
    'pl': ['Nowy przycisk <strong>„Udostępnij”</strong> obok „Wesprzyj projekt”: wyślij rozszerzenie przez Mastodon, Bluesky, diaspora* lub e-mail albo skopiuj link dla osób, którym może się przydać.'],
    'tr': ['«Projeyi destekle» yanında yeni <strong>«Paylaş»</strong> düğmesi: uzantıyı işine yarayacak kişilere Mastodon, Bluesky, diaspora* veya e-postayla gönderin ya da bağlantıyı kopyalayın.'],
    'ru': ['Новая кнопка <strong>«Поделиться»</strong> рядом с «Поддержать проект»: отправьте расширение через Mastodon, Bluesky, diaspora* или почту либо скопируйте ссылку для тех, кому оно пригодится.'],
    'ja': ['「プロジェクトを応援」の横に <strong>「シェアする」</strong> ボタンを追加：Mastodon、Bluesky、diaspora*、メールで送るか、リンクをコピーして役立ちそうな人に紹介できます。'],
    'ko': ['"프로젝트 응원" 옆에 <strong>"공유하기"</strong> 버튼 추가: Mastodon, Bluesky, diaspora*, 이메일로 보내거나 링크를 복사해 도움이 될 사람에게 알려 주세요.'],
    'zh_CN': ['“支持项目”旁新增 <strong>“分享”</strong> 按钮：通过 Mastodon、Bluesky、diaspora* 或邮件发送，或复制链接，分享给用得上的人。'],
    'zh_TW': ['「支持專案」旁新增 <strong>「分享」</strong> 按鈕：透過 Mastodon、Bluesky、diaspora* 或電子郵件傳送，或複製連結，分享給用得上的人。'],
  },
  '2.2.7': {
    'es': ['En un <strong>proyecto de Claude Code</strong>, el PDF, el .md y el .zip llevan el chat del proyecto y todos sus <strong>hilos</strong>.', '<strong>Ramas del chat</strong> en ChatGPT y Claude: las otras versiones que salen al editar un mensaje o regenerar una respuesta (las «2/3») van al final del PDF, del .md y del .zip. Se pueden ocultar con «Otras ramas».'],
    'en': ['In a <strong>Claude Code project</strong>, the PDF, .md and .zip include the project chat and all its <strong>threads</strong>.', '<strong>Chat branches</strong> in ChatGPT and Claude: the other versions created when you edit a message or regenerate a reply (the “2/3”) go at the end of the PDF, .md and .zip. Hide them with “Other branches”.'],
    'fr': ['Dans un <strong>projet Claude Code</strong>, le PDF, le .md et le .zip incluent le chat du projet et tous ses <strong>fils</strong>.', '<strong>Branches du chat</strong> dans ChatGPT et Claude : les autres versions créées en modifiant un message ou en régénérant une réponse (les « 2/3 ») vont à la fin du PDF, du .md et du .zip. Masquez-les avec « Autres branches ».'],
    'de': ['In einem <strong>Claude-Code-Projekt</strong> enthalten PDF, .md und .zip den Projekt-Chat und alle seine <strong>Threads</strong>.', '<strong>Chat-Zweige</strong> in ChatGPT und Claude: die anderen Versionen, die beim Bearbeiten einer Nachricht oder Neugenerieren entstehen („2/3“), stehen am Ende von PDF, .md und .zip. Mit „Andere Zweige“ ausblendbar.'],
    'it': ['In un <strong>progetto di Claude Code</strong>, il PDF, il .md e lo .zip includono la chat del progetto e tutti i suoi <strong>thread</strong>.', '<strong>Rami della chat</strong> in ChatGPT e Claude: le altre versioni create modificando un messaggio o rigenerando una risposta (i «2/3») vanno in fondo al PDF, al .md e allo .zip. Si nascondono con «Altri rami».'],
    'pt_BR': ['Num <strong>projeto do Claude Code</strong>, o PDF, o .md e o .zip incluem o chat do projeto e todas as suas <strong>threads</strong>.', '<strong>Ramos do chat</strong> no ChatGPT e no Claude: as outras versões criadas ao editar uma mensagem ou regenerar uma resposta (os “2/3”) vão no final do PDF, do .md e do .zip. Oculte-as com “Outros ramos”.'],
    'pt_PT': ['Num <strong>projeto do Claude Code</strong>, o PDF, o .md e o .zip incluem o chat do projeto e todas as suas <strong>threads</strong>.', '<strong>Ramos do chat</strong> no ChatGPT e no Claude: as outras versões criadas ao editar uma mensagem ou regenerar uma resposta (os «2/3») vão no fim do PDF, do .md e do .zip. Oculte-as com «Outros ramos».'],
    'nl': ['In een <strong>Claude Code-project</strong> bevatten de PDF, .md en .zip de projectchat en al zijn <strong>threads</strong>.', '<strong>Chatvertakkingen</strong> in ChatGPT en Claude: de andere versies die ontstaan als je een bericht bewerkt of een antwoord opnieuw genereert (de ‘2/3’) staan aan het eind van de PDF, .md en .zip. Verberg ze met ‘Andere vertakkingen’.'],
    'pl': ['W <strong>projekcie Claude Code</strong> PDF, .md i .zip zawierają czat projektu i wszystkie jego <strong>wątki</strong>.', '<strong>Gałęzie czatu</strong> w ChatGPT i Claude: inne wersje powstałe po edycji wiadomości lub ponownym wygenerowaniu odpowiedzi („2/3”) trafiają na koniec PDF, .md i .zip. Ukryjesz je opcją „Inne gałęzie”.'],
    'tr': ['Bir <strong>Claude Code projesinde</strong> PDF, .md ve .zip proje sohbetini ve tüm <strong>başlıklarını</strong> içerir.', 'ChatGPT ve Claude’da <strong>sohbet dalları</strong>: bir mesajı düzenleyince veya yanıtı yeniden oluşturunca çıkan diğer sürümler (“2/3”) PDF, .md ve .zip’in sonuna eklenir. “Diğer dallar” ile gizlenebilir.'],
    'ru': ['В <strong>проекте Claude Code</strong> PDF, .md и .zip включают чат проекта и все его <strong>ветки обсуждения</strong>.', '<strong>Ветки чата</strong> в ChatGPT и Claude: другие версии, появляющиеся при правке сообщения или повторной генерации ответа («2/3»), идут в конце PDF, .md и .zip. Скрыть их можно опцией «Другие ветки».'],
    'ja': ['<strong>Claude Code のプロジェクト</strong>では、PDF・.md・.zip にプロジェクトのチャットとすべての<strong>スレッド</strong>が入ります。', 'ChatGPT と Claude の<strong>チャットの分岐</strong>：メッセージを編集したり回答を再生成したりしてできる別のバージョン（「2/3」）が、PDF・.md・.zip の最後に入ります。「ほかの分岐」で非表示にできます。'],
    'ko': ['<strong>Claude Code 프로젝트</strong>에서는 PDF, .md, .zip에 프로젝트 채팅과 모든 <strong>스레드</strong>가 들어갑니다.', 'ChatGPT와 Claude의 <strong>채팅 분기</strong>: 메시지를 수정하거나 답변을 다시 생성해 생긴 다른 버전("2/3")이 PDF, .md, .zip의 끝에 들어갑니다. "다른 분기"로 숨길 수 있습니다.'],
    'zh_CN': ['在 <strong>Claude Code 项目</strong>中，PDF、.md 和 .zip 会包含项目聊天及其所有<strong>线程</strong>。', 'ChatGPT 和 Claude 的<strong>聊天分支</strong>：编辑消息或重新生成回答产生的其他版本（“2/3”）会放在 PDF、.md 和 .zip 的末尾。可用“其他分支”隐藏。'],
    'zh_TW': ['在 <strong>Claude Code 專案</strong>中，PDF、.md 和 .zip 會包含專案聊天及其所有<strong>討論串</strong>。', 'ChatGPT 和 Claude 的<strong>聊天分支</strong>：編輯訊息或重新產生回答產生的其他版本（「2/3」）會放在 PDF、.md 和 .zip 的末尾。可用「其他分支」隱藏。'],
  },
  '2.2.6': {
    'es': ['Las <strong>imágenes de ChatGPT</strong> (y de otras webs que solo las muestran con tu sesión) ya salen en el PDF. Nuevo botón <strong>«Descargar .zip»</strong>: el .md con las imágenes, los diseños y los artefactos de Claude en archivos aparte.'],
    'en': ['<strong>ChatGPT images</strong> (and those of other sites that only show them with your session) now appear in the PDF. New <strong>“Download .zip”</strong> button: the .md with images, designs and Claude artifacts as separate files.'],
    'fr': ['Les <strong>images de ChatGPT</strong> (et d’autres sites qui ne les affichent qu’avec votre session) apparaissent maintenant dans le PDF. Nouveau bouton <strong>« Télécharger .zip »</strong> : le .md avec les images, les maquettes et les artefacts de Claude dans des fichiers séparés.'],
    'de': ['<strong>Bilder aus ChatGPT</strong> (und anderen Websites, die sie nur mit Ihrer Sitzung zeigen) erscheinen jetzt im PDF. Neue Schaltfläche <strong>„.zip herunterladen“</strong>: die .md mit Bildern, Designs und Claude-Artefakten als eigene Dateien.'],
    'it': ['Le <strong>immagini di ChatGPT</strong> (e di altri siti che le mostrano solo con la tua sessione) ora compaiono nel PDF. Nuovo pulsante <strong>«Scarica .zip»</strong>: il .md con immagini, design e artefatti di Claude in file separati.'],
    'pt_BR': ['As <strong>imagens do ChatGPT</strong> (e de outros sites que só as mostram com sua sessão) agora aparecem no PDF. Novo botão <strong>“Baixar .zip”</strong>: o .md com imagens, designs e artefatos do Claude em arquivos separados.'],
    'pt_PT': ['As <strong>imagens do ChatGPT</strong> (e de outros sites que só as mostram com a sua sessão) já aparecem no PDF. Novo botão <strong>«Transferir .zip»</strong>: o .md com imagens, designs e artefactos do Claude em ficheiros separados.'],
    'nl': ['<strong>Afbeeldingen uit ChatGPT</strong> (en andere sites die ze alleen met je sessie tonen) staan nu in de PDF. Nieuwe knop <strong>‘.zip downloaden’</strong>: de .md met afbeeldingen, ontwerpen en artefacten van Claude als losse bestanden.'],
    'pl': ['<strong>Obrazy z ChatGPT</strong> (i innych stron, które pokazują je tylko w Twojej sesji) są teraz w PDF. Nowy przycisk <strong>„Pobierz .zip”</strong>: plik .md z obrazami, projektami i artefaktami Claude’a w osobnych plikach.'],
    'tr': ['<strong>ChatGPT görselleri</strong> (ve görselleri yalnızca oturumunuzla gösteren diğer siteler) artık PDF’de çıkıyor. Yeni <strong>“.zip indir”</strong> düğmesi: görseller, tasarımlar ve Claude Artifact’leri ayrı dosyalarda, .md ile birlikte.'],
    'ru': ['<strong>Изображения из ChatGPT</strong> (и других сайтов, которые показывают их только в вашей сессии) теперь попадают в PDF. Новая кнопка <strong>«Скачать .zip»</strong>: файл .md с изображениями, макетами и артефактами Claude в отдельных файлах.'],
    'ja': ['<strong>ChatGPT の画像</strong>（ログイン中にしか表示されない他のサイトの画像も）が PDF に入るようになりました。新しい<strong>「.zip をダウンロード」</strong>ボタン：.md と、画像・デザイン・Claude のアーティファクトを別ファイルで保存します。'],
    'ko': ['<strong>ChatGPT 이미지</strong>(로그인 상태에서만 보이는 다른 사이트의 이미지 포함)가 이제 PDF에 나옵니다. 새 <strong>".zip 다운로드"</strong> 버튼: .md와 이미지, 디자인, Claude 아티팩트를 별도 파일로 저장합니다.'],
    'zh_CN': ['<strong>ChatGPT 的图片</strong>（以及其他只在登录后显示图片的网站）现在会出现在 PDF 中。新增<strong>“下载 .zip”</strong>按钮：.md 以及单独保存的图片、设计和 Claude Artifacts。'],
    'zh_TW': ['<strong>ChatGPT 的圖片</strong>（以及其他只在登入後顯示圖片的網站）現在會出現在 PDF 中。新增<strong>「下載 .zip」</strong>按鈕：.md 以及另存的圖片、設計和 Claude Artifacts。'],
  },
  '2.2.5': {
    'es': ['Nuevo nombre: <strong>IA → PDF · MD · IA</strong>, porque ya guarda en PDF y en Markdown y pasa el chat a otra IA. Al pulsar el icono en una página que Chrome no deja leer se abre un panel lateral con «Mis IAs».'],
    'en': ['New name: <strong>AI → PDF · MD · AI</strong>, because it now saves to PDF and Markdown and passes the chat to another AI. Clicking the icon on a page Chrome won’t let it read opens a side panel with “My AIs”.'],
    'fr': ['Nouveau nom : <strong>IA → PDF · MD · IA</strong>, car elle enregistre en PDF et en Markdown et passe le chat à une autre IA. Cliquer sur l’icône sur une page que Chrome ne laisse pas lire ouvre un panneau latéral avec « Mes IA ».'],
    'de': ['Neuer Name: <strong>KI → PDF · MD · KI</strong>, denn sie speichert jetzt als PDF und Markdown und gibt den Chat an eine andere KI weiter. Ein Klick auf das Symbol auf einer Seite, die Chrome nicht lesen lässt, öffnet eine Seitenleiste mit „Meine KIs“.'],
    'it': ['Nuovo nome: <strong>IA → PDF · MD · IA</strong>, perché ora salva in PDF e in Markdown e passa la chat a un’altra IA. Premendo l’icona su una pagina che Chrome non lascia leggere si apre un pannello laterale con «Le mie IA».'],
    'pt_BR': ['Novo nome: <strong>IA → PDF · MD · IA</strong>, porque agora salva em PDF e em Markdown e passa o chat para outra IA. Clicar no ícone numa página que o Chrome não deixa ler abre um painel lateral com “Minhas IAs”.'],
    'pt_PT': ['Novo nome: <strong>IA → PDF · MD · IA</strong>, porque agora guarda em PDF e em Markdown e passa o chat para outra IA. Clicar no ícone numa página que o Chrome não deixa ler abre um painel lateral com “As minhas IAs”.'],
    'nl': ['Nieuwe naam: <strong>AI → PDF · MD · AI</strong>, want hij bewaart nu als PDF en Markdown en geeft de chat door aan een andere AI. Klik je op het pictogram op een pagina die Chrome niet laat lezen, dan opent een zijpaneel met ‘Mijn AI’s’.'],
    'pl': ['Nowa nazwa: <strong>AI → PDF · MD · AI</strong>, bo teraz zapisuje do PDF i Markdown oraz przekazuje czat innej AI. Kliknięcie ikony na stronie, której Chrome nie pozwala czytać, otwiera panel boczny z „Moje AI”.'],
    'tr': ['Yeni ad: <strong>YZ → PDF · MD · YZ</strong>; artık PDF ve Markdown olarak kaydediyor ve sohbeti başka bir yapay zekâya aktarıyor. Chrome’un okumaya izin vermediği bir sayfada simgeye tıklayınca “Yapay zekâlarım” ile yan panel açılır.'],
    'ru': ['Новое название: <strong>ИИ → PDF · MD · ИИ</strong>: теперь расширение сохраняет в PDF и Markdown и передаёт чат другому ИИ. На странице, которую Chrome не даёт читать, значок открывает боковую панель «Мои ИИ».'],
    'ja': ['新しい名前：<strong>AI → PDF · MD · AI</strong>。PDF と Markdown に保存でき、チャットを別の AI に渡せるようになったためです。Chrome が読み取りを許可しないページでアイコンを押すと、「マイ AI」のサイドパネルが開きます。'],
    'ko': ['새 이름: <strong>AI → PDF · MD · AI</strong>. 이제 PDF와 Markdown으로 저장하고 채팅을 다른 AI로 넘길 수 있기 때문입니다. Chrome이 읽기를 허용하지 않는 페이지에서 아이콘을 누르면 "내 AI" 사이드 패널이 열립니다.'],
    'zh_CN': ['新名称：<strong>AI → PDF · MD · AI</strong>，因为它现在可以保存为 PDF 和 Markdown，并把聊天交给另一个 AI。在 Chrome 不允许读取的页面上点击图标，会打开“我的 AI”侧边栏。'],
    'zh_TW': ['新名稱：<strong>AI → PDF · MD · AI</strong>，因為它現在可以儲存為 PDF 和 Markdown，並把聊天交給另一個 AI。在 Chrome 不允許讀取的頁面上點選圖示，會開啟「我的 AI」側邊欄。'],
  },
  '2.2.0': {
    'es': ['<strong>Nuevo: pasa el chat a otra IA o a otro modo.</strong> Marca tus IAs en «Mis IAs» (opciones de la extensión) y aparecerán como botones en la vista de impresión: copian el chat y abren esa IA, donde un botón «Pegar aquí el chat» lo pega. No se envía nada solo.'],
    'en': ['<strong>New: send the chat to another AI or mode.</strong> Tick your AIs under “My AIs” (extension options) and they appear as buttons in the print view: they copy the chat and open that AI, where a “Paste chat here” button pastes it. Nothing is sent on its own.'],
    'fr': ['<strong>Nouveau : envoyez le chat à une autre IA ou à un autre mode.</strong> Cochez vos IA dans « Mes IA » (options de l’extension) : elles apparaissent comme boutons dans la vue d’impression, copient le chat et ouvrent cette IA, où un bouton « Coller le chat ici » le colle. Rien n’est envoyé tout seul.'],
    'de': ['<strong>Neu: Chat an eine andere KI oder einen anderen Modus übergeben.</strong> Wählen Sie Ihre KIs unter „Meine KIs“ (Optionen der Erweiterung); sie erscheinen als Schaltflächen in der Druckansicht, kopieren den Chat und öffnen die KI, wo „Chat hier einfügen“ ihn einfügt. Es wird nichts von selbst gesendet.'],
    'it': ['<strong>Novità: passa la chat a un’altra IA o modalità.</strong> Spunta le tue IA in «Le mie IA» (opzioni dell’estensione) e appariranno come pulsanti nella vista di stampa: copiano la chat e aprono quell’IA, dove il pulsante «Incolla qui la chat» la incolla. Non viene inviato nulla da solo.'],
    'pt_BR': ['<strong>Novo: envie o chat para outra IA ou outro modo.</strong> Marque suas IAs em “Minhas IAs” (opções da extensão) e elas aparecem como botões na visualização de impressão: copiam o chat e abrem essa IA, onde o botão “Colar o chat aqui” o cola. Nada é enviado sozinho.'],
    'pt_PT': ['<strong>Novo: envie o chat para outra IA ou outro modo.</strong> Assinale as suas IAs em «As minhas IAs» (opções da extensão) e aparecem como botões na vista de impressão: copiam o chat e abrem essa IA, onde o botão «Colar o chat aqui» o cola. Nada é enviado sozinho.'],
    'nl': ['<strong>Nieuw: stuur de chat naar een andere AI of modus.</strong> Vink je AI’s aan bij ‘Mijn AI’s’ (opties van de extensie); ze verschijnen als knoppen in de afdrukweergave, kopiëren de chat en openen die AI, waar de knop ‘Chat hier plakken’ hem plakt. Er wordt niets vanzelf verzonden.'],
    'pl': ['<strong>Nowość: przekaż czat innej AI lub do innego trybu.</strong> Zaznacz swoje AI w „Moje AI” (opcje rozszerzenia), a pojawią się jako przyciski w widoku wydruku: kopiują czat i otwierają tę AI, gdzie przycisk „Wklej tutaj czat” go wkleja. Nic nie jest wysyłane samo.'],
    'tr': ['<strong>Yeni: sohbeti başka bir yapay zekâya veya moda aktarın.</strong> “Yapay zekâlarım” (uzantı seçenekleri) bölümünde kullandıklarınızı işaretleyin; yazdırma görünümünde düğme olarak çıkar, sohbeti kopyalar ve o yapay zekâyı açar, orada “Sohbeti buraya yapıştır” düğmesi yapıştırır. Hiçbir şey kendiliğinden gönderilmez.'],
    'ru': ['<strong>Новое: передайте чат другому ИИ или в другой режим.</strong> Отметьте свои ИИ в разделе «Мои ИИ» (настройки расширения) — они появятся кнопками в режиме печати: копируют чат и открывают этот ИИ, где кнопка «Вставить чат сюда» вставляет его. Ничего не отправляется само.'],
    'ja': ['<strong>新機能：チャットを別の AI や別のモードに渡せます。</strong>「マイ AI」（拡張機能のオプション）で使う AI を選ぶと、印刷ビューにボタンとして表示されます。チャットをコピーしてその AI を開き、「ここにチャットを貼り付け」ボタンで貼り付けます。自動で送信されることはありません。'],
    'ko': ['<strong>새 기능: 채팅을 다른 AI나 다른 모드로 넘기기.</strong> “내 AI”(확장 프로그램 옵션)에서 사용하는 AI를 선택하면 인쇄 보기에 버튼으로 표시됩니다. 채팅을 복사해 해당 AI를 열고, “여기에 채팅 붙여넣기” 버튼으로 붙여넣습니다. 자동으로 전송되지 않습니다.'],
    'zh_CN': ['<strong>新功能：把聊天转给另一个 AI 或另一种模式。</strong>在“我的 AI”（扩展程序选项）中勾选你使用的 AI，它们会以按钮形式出现在打印视图中：复制聊天并打开该 AI，再用“在此粘贴聊天”按钮粘贴。不会自动发送任何内容。'],
    'zh_TW': ['<strong>新功能：把聊天轉給另一個 AI 或另一種模式。</strong>在「我的 AI」（擴充功能選項）中勾選你使用的 AI，它們會以按鈕形式出現在列印檢視中：複製聊天並開啟該 AI，再用「在此貼上聊天」按鈕貼上。不會自動傳送任何內容。'],
  },
  '2.1.3': {
    'es': ['<strong>Nuevo: exporta a Markdown.</strong> Descarga un archivo .md o cópialo, con las mismas opciones que el PDF.',
           'ChatGPT: carga la conversación entera desde el principio, también en los modos Work y Codex, y el código sale con su formato y lenguaje.',
           'Los enlaces del PDF salen subrayados y en color.'],
    'en': ['<strong>New: export to Markdown.</strong> Download a .md file or copy it, with the same options as the PDF.',
           'ChatGPT: loads the whole conversation from the start, also in Work and Codex modes, and code keeps its formatting and language.',
           'Links in the PDF are now underlined and in colour.'],
    'fr': ['<strong>Nouveau : export en Markdown.</strong> Téléchargez un fichier .md ou copiez-le, avec les mêmes options que le PDF.',
           'ChatGPT : charge toute la conversation depuis le début, y compris dans les modes Work et Codex, et le code garde sa mise en forme et son langage.',
           'Les liens du PDF sont désormais soulignés et en couleur.'],
    'de': ['<strong>Neu: Export als Markdown.</strong> Laden Sie eine .md-Datei herunter oder kopieren Sie sie – mit denselben Optionen wie beim PDF.',
           'ChatGPT: lädt das ganze Gespräch von Anfang an, auch in den Modi Work und Codex, und Code behält Formatierung und Sprache.',
           'Links im PDF sind jetzt unterstrichen und farbig.'],
    'it': ['<strong>Novità: esportazione in Markdown.</strong> Scarica un file .md o copialo, con le stesse opzioni del PDF.',
           'ChatGPT: carica tutta la conversazione dall’inizio, anche nelle modalità Work e Codex, e il codice mantiene formattazione e linguaggio.',
           'I link nel PDF ora sono sottolineati e colorati.'],
    'pt_BR': ['<strong>Novo: exportar para Markdown.</strong> Baixe um arquivo .md ou copie-o, com as mesmas opções do PDF.',
              'ChatGPT: carrega a conversa inteira desde o início, também nos modos Work e Codex, e o código mantém a formatação e a linguagem.',
           'Os links do PDF agora saem sublinhados e coloridos.'],
    'pt_PT': ['<strong>Novo: exportar para Markdown.</strong> Transfira um ficheiro .md ou copie-o, com as mesmas opções do PDF.',
              'ChatGPT: carrega a conversa inteira desde o início, também nos modos Work e Codex, e o código mantém a formatação e a linguagem.',
           'As ligações do PDF passam a sair sublinhadas e a cores.'],
    'nl': ['<strong>Nieuw: exporteren naar Markdown.</strong> Download een .md-bestand of kopieer het, met dezelfde opties als de pdf.',
           'ChatGPT: laadt het hele gesprek vanaf het begin, ook in de modi Work en Codex, en code behoudt opmaak en taal.',
           'Links in de pdf zijn nu onderstreept en gekleurd.'],
    'pl': ['<strong>Nowość: eksport do Markdown.</strong> Pobierz plik .md lub go skopiuj, z tymi samymi opcjami co PDF.',
           'ChatGPT: wczytuje całą rozmowę od początku, także w trybach Work i Codex, a kod zachowuje formatowanie i język.',
           'Linki w pliku PDF są teraz podkreślone i kolorowe.'],
    'tr': ['<strong>Yeni: Markdown olarak dışa aktarın.</strong> PDF ile aynı seçeneklerle bir .md dosyası indirin veya kopyalayın.',
           'ChatGPT: Work ve Codex modlarında da sohbetin tamamını baştan yükler; kod biçimini ve dilini korur.',
           "PDF'teki bağlantılar artık altı çizili ve renkli."],
    'ru': ['<strong>Новое: экспорт в Markdown.</strong> Скачайте файл .md или скопируйте текст — с теми же настройками, что и для PDF.',
           'ChatGPT: загружает весь разговор с самого начала, в том числе в режимах Work и Codex, а код сохраняет оформление и язык.',
           'Ссылки в PDF теперь подчёркнуты и выделены цветом.'],
    'ja': ['<strong>新機能：Markdown で書き出し。</strong>PDF と同じオプションで、.md ファイルをダウンロードまたはコピーできます。',
           'ChatGPT：Work モードや Codex モードでも会話全体を最初から読み込み、コードは書式と言語を保ちます。',
           'PDF 内のリンクに下線と色が付くようになりました。'],
    'ko': ['<strong>새 기능: Markdown으로 내보내기.</strong> PDF와 같은 옵션으로 .md 파일을 다운로드하거나 복사할 수 있습니다.',
           'ChatGPT: Work 및 Codex 모드에서도 대화 전체를 처음부터 불러오며, 코드는 서식과 언어를 유지합니다.',
           'PDF의 링크가 이제 밑줄과 색으로 표시됩니다.'],
    'zh_CN': ['<strong>新功能：导出为 Markdown。</strong>可下载 .md 文件或复制内容，选项与 PDF 相同。',
              'ChatGPT：在 Work 和 Codex 模式下也会从头加载整个对话，代码保留格式和语言。',
           'PDF 中的链接现在带下划线并以彩色显示。'],
    'zh_TW': ['<strong>新功能：匯出為 Markdown。</strong>可下載 .md 檔案或複製內容，選項與 PDF 相同。',
              'ChatGPT：在 Work 和 Codex 模式下也會從頭載入整段對話，程式碼保留格式和語言。',
           'PDF 中的連結現在會加上底線並以彩色顯示。'],
  },
  '2.1.2': {
    'es': ['Perplexity: la respuesta ya no sale repetida y se incluye tu pregunta.'],
    'en': ['Perplexity: the answer no longer appears twice and your question is included.'],
    'fr': ['Perplexity : la réponse n’apparaît plus en double et votre question est incluse.'],
    'de': ['Perplexity: Die Antwort erscheint nicht mehr doppelt und Ihre Frage ist enthalten.'],
    'it': ['Perplexity: la risposta non compare più due volte e viene inclusa la tua domanda.'],
    'pt_BR': ['Perplexity: a resposta não aparece mais repetida e sua pergunta é incluída.'],
    'pt_PT': ['Perplexity: a resposta já não aparece repetida e a sua pergunta é incluída.'],
    'nl': ['Perplexity: het antwoord verschijnt niet meer dubbel en je vraag staat erbij.'],
    'pl': ['Perplexity: odpowiedź nie pojawia się już podwójnie, a Twoje pytanie jest dołączone.'],
    'tr': ['Perplexity: yanıt artık iki kez görünmüyor ve sorunuz da ekleniyor.'],
    'ru': ['Perplexity: ответ больше не повторяется, и добавляется ваш вопрос.'],
    'ja': ['Perplexity：回答が重複しなくなり、あなたの質問も含まれるようになりました。'],
    'ko': ['Perplexity: 답변이 더 이상 중복되지 않으며 질문도 함께 포함됩니다.'],
    'zh_CN': ['Perplexity：回答不再重复出现，并会包含你的问题。'],
    'zh_TW': ['Perplexity：回答不再重複出現，並會包含你的問題。'],
  },
  '2.1.1': {
    'es': ['Copilot: funciona en la nueva web y recorre las conversaciones largas sin repetir ni desordenar mensajes.'],
    'en': ['Copilot: works on the new website and goes through long conversations without repeating or reordering messages.'],
    'fr': ['Copilot : fonctionne sur le nouveau site et parcourt les longues conversations sans répéter ni mélanger les messages.'],
    'de': ['Copilot: funktioniert auf der neuen Website und erfasst lange Gespräche, ohne Nachrichten zu wiederholen oder zu vertauschen.'],
    'it': ['Copilot: funziona sul nuovo sito e percorre le conversazioni lunghe senza ripetere né mescolare i messaggi.'],
    'pt_BR': ['Copilot: funciona no novo site e percorre conversas longas sem repetir nem embaralhar mensagens.'],
    'pt_PT': ['Copilot: funciona no novo site e percorre conversas longas sem repetir nem baralhar mensagens.'],
    'nl': ['Copilot: werkt op de nieuwe website en doorloopt lange gesprekken zonder berichten te herhalen of door elkaar te halen.'],
    'pl': ['Copilot: działa w nowej wersji strony i obejmuje długie rozmowy bez powtarzania i mieszania wiadomości.'],
    'tr': ['Copilot: yeni web sitesinde çalışır ve uzun sohbetleri mesajları tekrarlamadan veya karıştırmadan dolaşır.'],
    'ru': ['Copilot: работает на новом сайте и проходит длинные разговоры, не повторяя и не перемешивая сообщения.'],
    'ja': ['Copilot：新しいサイトに対応し、長い会話もメッセージの重複や順序の乱れなく読み込みます。'],
    'ko': ['Copilot: 새 웹사이트에서 작동하며, 긴 대화도 메시지가 중복되거나 순서가 바뀌지 않게 불러옵니다.'],
    'zh_CN': ['Copilot：支持新网站，长对话也能完整读取，消息不会重复或错乱。'],
    'zh_TW': ['Copilot：支援新網站，長對話也能完整讀取，訊息不會重複或錯亂。'],
  },
  '2.1.0': {
    'es': ['Claude: imprime también los artefactos (documentos, código y diseños) con el botón «Incluir el artefacto».'],
    'en': ['Claude: also prints artifacts (documents, code and designs) with the “Include the artifact” button.'],
    'fr': ['Claude : imprime aussi les artefacts (documents, code et maquettes) avec le bouton « Inclure l’artefact ».'],
    'de': ['Claude: druckt auch Artefakte (Dokumente, Code und Designs) mit der Schaltfläche „Artefakt einbeziehen“.'],
    'it': ['Claude: stampa anche gli artefatti (documenti, codice e design) con il pulsante «Includi l’artefatto».'],
    'pt_BR': ['Claude: imprime também os artefatos (documentos, código e designs) com o botão “Incluir o artefato”.'],
    'pt_PT': ['Claude: imprime também os artefactos (documentos, código e designs) com o botão «Incluir o artefacto».'],
    'nl': ['Claude: drukt ook artefacten af (documenten, code en ontwerpen) met de knop ‘Artefact opnemen’.'],
    'pl': ['Claude: drukuje też artefakty (dokumenty, kod i projekty) za pomocą przycisku „Dołącz artefakt”.'],
    'tr': ['Claude: “Yapıtı ekle” düğmesiyle yapıtları (belgeler, kod ve tasarımlar) da yazdırır.'],
    'ru': ['Claude: печатает и артефакты (документы, код и макеты) с помощью кнопки «Добавить артефакт».'],
    'ja': ['Claude：「アーティファクトを含める」ボタンで、アーティファクト（文書、コード、デザイン）も印刷できます。'],
    'ko': ['Claude: “아티팩트 포함” 버튼으로 아티팩트(문서, 코드, 디자인)도 인쇄합니다.'],
    'zh_CN': ['Claude：通过“包含工件”按钮，也能打印工件（文档、代码和设计）。'],
    'zh_TW': ['Claude：透過「包含成品」按鈕，也能列印成品（文件、程式碼和設計）。'],
  },
}

PAGE_KEYS = ['newsKicker', 'newsLead', 'newsVersion', 'newsOff', 'newsAll']


def note_key(version):
    return 'news_' + version.replace('.', '_')


KEYS = PAGE_KEYS + ['newsVersions'] + [note_key(v) for v in NOTES]


def messages(lang):
    """Textos de la página de novedades para un idioma."""
    d = dict(zip(PAGE_KEYS, PAGE[lang]))
    d['newsVersions'] = ','.join(NOTES)          # igual en todos: lo lee background.js
    for v, by_lang in NOTES.items():
        d[note_key(v)] = '\n'.join(by_lang[lang])
    return d


def check():
    errors = []
    for lang in LANGS:
        if lang not in PAGE: errors.append(f'novedades: falta la página en {lang}')
        for v, by_lang in NOTES.items():
            if not by_lang.get(lang): errors.append(f'novedades: faltan las notas de {v} en {lang}')
    return errors
