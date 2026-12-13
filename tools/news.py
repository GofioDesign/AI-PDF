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
