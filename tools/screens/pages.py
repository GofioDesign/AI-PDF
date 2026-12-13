# Página de capturas por idioma en GitHub: store/chrome/vista/<idioma>/README.md (y un índice).
# El enlace va en la descripción de la tienda de cada idioma (tools/store_descriptions.py, SHOTS_LINK).
#   python3 tools/screens/pages.py
import os
REPO = 'https://github.com/GofioDesign/IA-PDF.MD.IA'
SHOTS_URL = REPO + '/tree/main/store/chrome/vista/{lang}'
# título, ver capturas, 5 pies (vista, oscuro, Mis IAs, hilos, ramas), ilustraciones
C = {
 'es': ('Capturas', 'Ver capturas', ['Vista limpia, lista para imprimir o guardar en PDF, Markdown o .zip', 'Tema oscuro en pantalla, con el código resaltado', '«Mis IAs»: elige a qué IAs pasar el chat', 'Proyectos de Claude Code: elige qué hilos incluir (beta)', 'Otras ramas del chat al editar o regenerar (beta)'], 'Ilustraciones'),
 'en': ('Screenshots', 'See screenshots', ['Clean view, ready to print or save as PDF, Markdown or .zip', 'Dark theme on screen, with highlighted code', '"My AIs": choose which AIs to pass the chat to', 'Claude Code projects: choose which threads to include (beta)', 'Other branches of the chat when you edit or regenerate (beta)'], 'Illustrations'),
 'fr': ('Captures d’écran', 'Voir les captures', ['Vue épurée, prête à imprimer ou à enregistrer en PDF, Markdown ou .zip', 'Thème sombre à l’écran, avec le code coloré', '« Mes IA » : choisissez à quelles IA transmettre le chat', 'Projets Claude Code : choisissez les fils à inclure (bêta)', 'Autres branches du chat après modification ou régénération (bêta)'], 'Illustrations'),
 'de': ('Screenshots', 'Screenshots ansehen', ['Saubere Ansicht, bereit zum Drucken oder Speichern als PDF, Markdown oder .zip', 'Dunkles Design am Bildschirm, mit hervorgehobenem Code', '„Meine KIs“: Wählen Sie, an welche KIs der Chat gehen kann', 'Claude-Code-Projekte: Wählen Sie die Threads aus (Beta)', 'Weitere Zweige des Chats nach Bearbeiten oder Neugenerieren (Beta)'], 'Illustrationen'),
 'it': ('Screenshot', 'Vedi gli screenshot', ['Vista pulita, pronta da stampare o salvare in PDF, Markdown o .zip', 'Tema scuro sullo schermo, con il codice evidenziato', '«Le mie IA»: scegli a quali IA passare la chat', 'Progetti di Claude Code: scegli quali thread includere (beta)', 'Altri rami della chat dopo una modifica o rigenerazione (beta)'], 'Illustrazioni'),
 'pt_BR': ('Capturas de tela', 'Ver capturas de tela', ['Visão limpa, pronta para imprimir ou salvar em PDF, Markdown ou .zip', 'Tema escuro na tela, com o código destacado', '«Minhas IAs»: escolha para quais IAs passar o chat', 'Projetos do Claude Code: escolha quais threads incluir (beta)', 'Outras ramificações do chat ao editar ou gerar de novo (beta)'], 'Ilustrações'),
 'pt_PT': ('Capturas de ecrã', 'Ver capturas de ecrã', ['Vista limpa, pronta para imprimir ou guardar em PDF, Markdown ou .zip', 'Tema escuro no ecrã, com o código realçado', '«As minhas IAs»: escolha para que IAs passar o chat', 'Projetos do Claude Code: escolha que threads incluir (beta)', 'Outros ramos do chat ao editar ou gerar de novo (beta)'], 'Ilustrações'),
 'nl': ('Schermafbeeldingen', 'Schermafbeeldingen bekijken', ['Strak overzicht, klaar om af te drukken of op te slaan als pdf, Markdown of .zip', 'Donker thema op het scherm, met gemarkeerde code', '‘Mijn AI’s’: kies aan welke AI’s je de chat doorgeeft', 'Claude Code-projecten: kies welke threads erin komen (bèta)', 'Andere vertakkingen van de chat na bewerken of opnieuw maken (bèta)'], 'Illustraties'),
 'pl': ('Zrzuty ekranu', 'Zobacz zrzuty ekranu', ['Przejrzysty widok gotowy do druku lub zapisu do PDF, Markdown albo .zip', 'Ciemny motyw na ekranie z podświetlonym kodem', '„Moje AI”: wybierz, którym AI przekazywać czat', 'Projekty Claude Code: wybierz wątki do dołączenia (beta)', 'Inne gałęzie czatu po edycji lub ponownym wygenerowaniu (beta)'], 'Ilustracje'),
 'tr': ('Ekran görüntüleri', 'Ekran görüntülerine bak', ['Yazdırmaya veya PDF, Markdown ya da .zip olarak kaydetmeye hazır temiz görünüm', 'Vurgulu kodla ekranda koyu tema', '«Yapay zekâlarım»: sohbeti hangi yapay zekâlara aktaracağınızı seçin', 'Claude Code projeleri: eklenecek başlıkları seçin (beta)', 'Düzenleme veya yeniden oluşturmadan sonra sohbetin diğer dalları (beta)'], 'Çizimler'),
 'ru': ('Скриншоты', 'Посмотреть скриншоты', ['Чистый вид, готовый к печати или сохранению в PDF, Markdown или .zip', 'Тёмная тема на экране, с подсветкой кода', '«Мои ИИ»: выберите, каким ИИ передавать чат', 'Проекты Claude Code: выберите, какие ветки включить (бета)', 'Другие ветки чата после редактирования или повторной генерации (бета)'], 'Иллюстрации'),
 'ja': ('スクリーンショット', 'スクリーンショットを見る', ['すっきりした表示。印刷、PDF、Markdown、.zip に保存できます', '画面ではダークテーマ、コードは色分け', '「マイ AI」：会話を渡す AI を選べます', 'Claude Code のプロジェクト：含めるスレッドを選択（ベータ）', '編集や再生成でできたチャットの別ブランチ（ベータ）'], 'イラスト'),
 'ko': ('스크린샷', '스크린샷 보기', ['인쇄하거나 PDF, Markdown, .zip으로 저장할 수 있는 깔끔한 화면', '코드 강조가 적용된 화면용 다크 테마', '"내 AI": 대화를 넘길 AI를 고르세요', 'Claude Code 프로젝트: 포함할 스레드 선택(베타)', '수정하거나 다시 생성할 때 생긴 채팅의 다른 분기(베타)'], '일러스트'),
 'zh_CN': ('截图', '查看截图', ['简洁视图，可打印或保存为 PDF、Markdown 或 .zip', '屏幕上的深色主题，代码高亮显示', '“我的 AI”：选择要把对话交给哪些 AI', 'Claude Code 项目：选择要包含的线程（测试版）', '编辑或重新生成后产生的对话其他分支（测试版）'], '插图'),
 'zh_TW': ('截圖', '查看截圖', ['簡潔檢視，可列印或儲存為 PDF、Markdown 或 .zip', '螢幕上的深色主題，程式碼醒目顯示', '「我的 AI」：選擇要把對話交給哪些 AI', 'Claude Code 專案：選擇要包含的討論串（測試版）', '編輯或重新產生後出現的對話其他分支（測試版）'], '插圖'),
}
FILES = ['01-vista', '02-oscuro', '03-mis-ias', '04-hilos', '05-ramas']
NAMES = {'es': 'Español', 'en': 'English', 'fr': 'Français', 'de': 'Deutsch', 'it': 'Italiano', 'pt_BR': 'Português (Brasil)',
         'pt_PT': 'Português (Portugal)', 'nl': 'Nederlands', 'pl': 'Polski', 'tr': 'Türkçe', 'ru': 'Русский', 'ja': '日本語',
         'ko': '한국어', 'zh_CN': '简体中文', 'zh_TW': '繁體中文'}

if __name__ == '__main__':
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'store', 'chrome')
    for lang, (title, _, caps, ill) in C.items():
        md = [f'# IA → PDF · MD · IA — {title}', '', ' · '.join(f'[{NAMES[l]}](../{l}/)' if l != lang else f'**{NAMES[l]}**' for l in C), '']
        for f, cap in zip(FILES, caps):
            md += [f'### {cap}', '', f'![{cap}]({f}.png)', '']
        if os.path.isdir(os.path.join(root, 'capturas', lang)):
            md += [f'## {ill}', '']
            md += [f'![](../../capturas/{lang}/0{i}.png)' for i in range(1, 6)]
            md += ['']
        md += [f'[{REPO}]({REPO})', '']
        open(os.path.join(root, 'vista', lang, 'README.md'), 'w', encoding='utf-8').write('\n'.join(md))
    idx = ['# IA → PDF · MD · IA', '', 'Capturas por idioma · Screenshots by language', '']
    idx += [f'- [{NAMES[l]}]({l}/)' for l in C] + ['', 'Generadas con `node tools/screens/shots.js` y `python3 tools/screens/pages.py`.', '']
    open(os.path.join(root, 'vista', 'README.md'), 'w', encoding='utf-8').write('\n'.join(idx))
    print('OK', len(C))
