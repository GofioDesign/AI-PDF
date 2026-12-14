# Versión para Firefox (addons.mozilla.org) a partir de la misma carpeta extension/.
#   python3 tools/firefox.py            → dist/firefox/ y dist/ia-pdf-md-ia-<versión>-firefox.zip
# Lo llama build.sh. Cambia solo lo que Firefox necesita:
#   - manifest: background.scripts en vez de service worker, sidebar_action en vez de
#     side_panel (y sin el permiso sidePanel), id de gecko y data_collection_permissions;
#   - _locales: los textos que nombran Chrome (o su tienda y su diálogo de permisos).
# El código JS detecta Firefox por sí mismo (browser.sidebarAction, moz-extension:).
import json, os, re, shutil, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'extension')

# Fijo para siempre: AMO identifica la extensión por este id (cambiarlo = otra extensión).
GECKO_ID = 'ia-pdf-md-ia@gofiodesign.eu'
# 140 = ESR actual; necesaria para data_collection_permissions (obligatorio en extensiones nuevas).
MIN_VERSION = '140.0'

# Textos propios de Firefox ({name} = nombre de la extensión en ese idioma).
# step1Text: Firefox la deja ya fijada (action.default_area = navbar); si no, se fija
#   desde el engranaje del menú de extensiones, no con una chincheta.
# reviewText: la tienda es Firefox Add-ons.
# permNote: el diálogo de permisos de Firefox no resalta «Denegar».
FX = {
  'es': (
    'Firefox suele dejar el icono ya en la barra, arriba a la derecha. Si no lo ves, pulsa la <strong>pieza de puzle</strong>, después el <strong>engranaje</strong> junto a «{name}» y elige <strong>Fijar a la barra de herramientas</strong>.',
    'Una valoración en Firefox Add-ons ayuda a que otras personas la encuentren.',
    'Al marcar una IA, Firefox te preguntará si la extensión puede acceder a tus datos en esa web. Pulsa «Permitir»: sin el permiso no aparece el botón «Pegar aquí el chat» (solo queda el Ctrl+V). La extensión solo usa la web cuando pulsas un botón «Pasar a».'),
  'en': (
    'Firefox usually puts the icon on the toolbar, at the top right. If you don’t see it, click the <strong>puzzle piece</strong>, then the <strong>gear</strong> next to “{name}” and choose <strong>Pin to Toolbar</strong>.',
    'A rating on Firefox Add-ons helps other people find it.',
    'When you tick an AI, Firefox will ask whether the extension can access your data on that site. Click “Allow”: without the permission the “Paste chat here” button won’t appear (only Ctrl+V is left). The extension only uses the site when you click a “Send to” button.'),
  'fr': (
    'Firefox place en général l’icône dans la barre, en haut à droite. Si vous ne la voyez pas, cliquez sur la <strong>pièce de puzzle</strong>, puis sur la <strong>roue dentée</strong> à côté de « {name} » et choisissez <strong>Épingler à la barre d’outils</strong>.',
    'Une note sur Firefox Add-ons aide d’autres personnes à la trouver.',
    'Quand vous cochez une IA, Firefox demande si l’extension peut accéder à vos données sur ce site. Cliquez sur « Autoriser » : sans l’autorisation, le bouton « Coller le chat ici » n’apparaît pas (il reste Ctrl+V). L’extension n’utilise le site que lorsque vous cliquez sur « Envoyer à ».'),
  'de': (
    'Firefox legt das Symbol meist schon oben rechts in die Symbolleiste. Wenn du es nicht siehst, klicke auf das <strong>Puzzleteil</strong>, dann auf das <strong>Zahnrad</strong> neben „{name}“ und wähle <strong>An Symbolleiste anheften</strong>.',
    'Eine Bewertung bei Firefox Add-ons hilft anderen, sie zu finden.',
    'Wenn du eine KI anhakst, fragt Firefox, ob die Erweiterung auf deine Daten auf dieser Website zugreifen darf. Klicke auf „Zulassen“: Ohne die Berechtigung erscheint die Schaltfläche „Chat hier einfügen“ nicht (es bleibt Strg+V). Die Erweiterung nutzt die Website nur, wenn du auf „Senden an“ klickst.'),
  'it': (
    'Di solito Firefox mette già l’icona nella barra, in alto a destra. Se non la vedi, fai clic sul <strong>pezzo di puzzle</strong>, poi sull’<strong>ingranaggio</strong> accanto a «{name}» e scegli <strong>Fissa alla barra degli strumenti</strong>.',
    'Una valutazione su Firefox Add-ons aiuta altre persone a trovarla.',
    'Quando selezioni un’IA, Firefox chiede se l’estensione può accedere ai tuoi dati su quel sito. Premi «Consenti»: senza il permesso il pulsante «Incolla qui la chat» non compare (resta Ctrl+V). L’estensione usa il sito solo quando premi un pulsante «Invia a».'),
  'pt_BR': (
    'O Firefox costuma deixar o ícone já na barra, no canto superior direito. Se não o vir, clique na <strong>peça de quebra-cabeça</strong>, depois na <strong>engrenagem</strong> ao lado de “{name}” e escolha <strong>Fixar na barra de ferramentas</strong>.',
    'Uma avaliação no Firefox Add-ons ajuda outras pessoas a encontrá-la.',
    'Ao marcar uma IA, o Firefox vai perguntar se a extensão pode acessar seus dados nesse site. Clique em “Permitir”: sem a permissão o botão “Colar o chat aqui” não aparece (fica só o Ctrl+V). A extensão só usa o site quando você clica em “Enviar para”.'),
  'pt_PT': (
    'O Firefox costuma deixar o ícone já na barra, no canto superior direito. Se não o vir, clique na <strong>peça de puzzle</strong>, depois na <strong>roda dentada</strong> junto a «{name}» e escolha <strong>Afixar à barra de ferramentas</strong>.',
    'Uma avaliação no Firefox Add-ons ajuda outras pessoas a encontrá-la.',
    'Ao marcar uma IA, o Firefox vai perguntar se a extensão pode aceder aos seus dados nesse site. Clique em “Permitir”: sem a permissão o botão “Colar o chat aqui” não aparece (fica só o Ctrl+V). A extensão só usa o site quando clica em “Enviar para”.'),
  'nl': (
    'Firefox zet het pictogram meestal al rechtsboven in de werkbalk. Zie je het niet, klik dan op het <strong>puzzelstukje</strong>, daarna op het <strong>tandwiel</strong> naast ‘{name}’ en kies <strong>Vastmaken aan werkbalk</strong>.',
    'Een beoordeling op Firefox Add-ons helpt anderen haar te vinden.',
    'Als je een AI aanvinkt, vraagt Firefox of de extensie toegang mag hebben tot je gegevens op die site. Klik op ‘Toestaan’: zonder toestemming verschijnt de knop ‘Chat hier plakken’ niet (alleen Ctrl+V blijft). De extensie gebruikt de site alleen als je op ‘Sturen naar’ klikt.'),
  'pl': (
    'Firefox zwykle od razu umieszcza ikonę na pasku, w prawym górnym rogu. Jeśli jej nie widzisz, kliknij <strong>puzzel</strong>, potem <strong>koło zębate</strong> obok „{name}” i wybierz <strong>Przypnij do paska narzędzi</strong>.',
    'Ocena w Firefox Add-ons pomaga innym je znaleźć.',
    'Gdy zaznaczysz AI, Firefox zapyta, czy rozszerzenie może uzyskać dostęp do Twoich danych na tej stronie. Kliknij „Zezwól”: bez uprawnienia nie pojawi się przycisk „Wklej tu czat” (zostaje Ctrl+V). Rozszerzenie używa strony tylko po kliknięciu „Wyślij do”.'),
  'tr': (
    'Firefox simgeyi genellikle sağ üstteki araç çubuğuna koyar. Görmüyorsan <strong>yapboz parçasına</strong>, ardından “{name}” yanındaki <strong>dişli çarka</strong> tıkla ve <strong>Araç çubuğuna sabitle</strong>yi seç.',
    'Firefox Add-ons’ta bir değerlendirme, başkalarının onu bulmasına yardımcı olur.',
    'Bir yapay zekâyı işaretlediğinde Firefox, uzantının o sitedeki verilerine erişip erişemeyeceğini sorar. “İzin ver”e tıkla: izin olmadan “Sohbeti buraya yapıştır” düğmesi görünmez (yalnızca Ctrl+V kalır). Uzantı siteyi yalnızca “Gönder” düğmesine bastığında kullanır.'),
  'ru': (
    'Обычно Firefox сразу помещает значок на панель, в правый верхний угол. Если его не видно, нажмите <strong>значок пазла</strong>, затем <strong>шестерёнку</strong> рядом с «{name}» и выберите <strong>Закрепить на панели инструментов</strong>.',
    'Оценка в Firefox Add-ons помогает другим его найти.',
    'Когда вы отмечаете ИИ, Firefox спросит, может ли расширение получать доступ к вашим данным на этом сайте. Нажмите «Разрешить»: без разрешения кнопка «Вставить чат сюда» не появится (останется Ctrl+V). Расширение использует сайт, только когда вы нажимаете «Передать в».'),
  'ja': (
    'Firefox では通常、アイコンは最初から右上のツールバーにあります。見当たらない場合は<strong>パズルのピース</strong>を押し、「{name}」の横の<strong>歯車</strong>から<strong>ツールバーにピン留め</strong>を選びます。',
    'Firefox Add-ons で評価していただくと、ほかの人が見つけやすくなります。',
    'AI にチェックを入れると、Firefox がそのサイトのデータへのアクセスを拡張機能に許可するか尋ねます。「許可」を押してください。許可しないと「ここにチャットを貼り付け」ボタンは表示されません（Ctrl+V のみ）。拡張機能がサイトを使うのは「送信先」ボタンを押したときだけです。'),
  'ko': (
    'Firefox는 보통 아이콘을 오른쪽 위 툴바에 바로 놓습니다. 보이지 않으면 <strong>퍼즐 조각</strong>을 누른 다음 ‘{name}’ 옆의 <strong>톱니바퀴</strong>에서 <strong>도구 모음에 고정</strong>을 선택하세요.',
    'Firefox Add-ons에 평가를 남기면 다른 사람들이 찾는 데 도움이 됩니다.',
    'AI를 선택하면 Firefox가 확장 프로그램이 해당 사이트의 데이터에 접근해도 되는지 묻습니다. "허용"을 누르세요. 권한이 없으면 "여기에 채팅 붙여넣기" 버튼이 나타나지 않습니다(Ctrl+V만 가능). 확장 프로그램은 "보내기" 버튼을 누를 때만 사이트를 사용합니다.'),
  'zh_CN': (
    'Firefox 通常会直接把图标放在右上角的工具栏上。如果看不到，请点击<strong>拼图</strong>图标，再点击“{name}”旁边的<strong>齿轮</strong>，选择<strong>固定到工具栏</strong>。',
    '在 Firefox 附加组件网站上给出评分，可以帮助更多人找到它。',
    '勾选某个 AI 时，Firefox 会询问是否允许扩展程序访问你在该网站上的数据。请点击“允许”：没有该权限，“在此粘贴聊天”按钮就不会出现（只能用 Ctrl+V）。扩展程序只在你点击“发送到”按钮时使用该网站。'),
  'zh_TW': (
    'Firefox 通常會直接把圖示放在右上角的工具列上。如果看不到，請點選<strong>拼圖</strong>圖示，再點選「{name}」旁的<strong>齒輪</strong>，選擇<strong>釘選到工具列</strong>。',
    '在 Firefox 附加元件網站上給予評分，可以幫助更多人找到它。',
    '勾選某個 AI 時，Firefox 會詢問是否允許擴充功能存取你在該網站上的資料。請點選「允許」：沒有這項權限，「在此貼上聊天」按鈕就不會出現（只能用 Ctrl+V）。擴充功能只在你點選「傳送到」按鈕時使用該網站。'),
}
FX_KEYS = ('step1Text', 'reviewText', 'permNote')


def manifest(m):
    m = json.loads(json.dumps(m))
    m['permissions'] = [p for p in m['permissions'] if p != 'sidePanel']
    m.pop('side_panel', None)
    m['background'] = {'scripts': ['targets.js', 'background.js']}
    m['action']['default_area'] = 'navbar'
    m['sidebar_action'] = {
        'default_panel': 'options/panel.html?from=sidebar',
        'default_title': '__MSG_extName__',
        'default_icon': m['icons'],
        'open_at_install': False,
    }
    m['browser_specific_settings'] = {'gecko': {
        'id': GECKO_ID,
        'strict_min_version': MIN_VERSION,
        'data_collection_permissions': {'required': ['none']},
    }}
    return m


def messages(lang, d):
    name = d['extName']['message']
    for key, text in zip(FX_KEYS, FX[lang]):
        d[key]['message'] = text.replace('{name}', name)
    for key, v in d.items():
        if key not in FX_KEYS:
            v['message'] = v['message'].replace('Chrome', 'Firefox')
    left = [k for k, v in d.items() if re.search('chrome', v['message'], re.I) and 'url' not in k.lower()]
    if left:
        sys.exit(f'{lang}: siguen nombrando Chrome: {left}')
    return d


def build(out_dir):
    if os.path.exists(out_dir):
        shutil.rmtree(out_dir)
    shutil.copytree(SRC, out_dir, ignore=shutil.ignore_patterns('.*'))
    mpath = os.path.join(out_dir, 'manifest.json')
    m = manifest(json.load(open(mpath, encoding='utf-8')))
    json.dump(m, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    langs = sorted(os.listdir(os.path.join(out_dir, '_locales')))
    if sorted(FX) != langs:
        sys.exit(f'Idiomas distintos en FX y _locales: {sorted(set(FX) ^ set(langs))}')
    for lang in langs:
        p = os.path.join(out_dir, '_locales', lang, 'messages.json')
        d = messages(lang, json.load(open(p, encoding='utf-8')))
        json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    return m['version']


def main():
    dist = os.path.join(ROOT, 'dist')
    out_dir = os.path.join(dist, 'firefox')
    version = build(out_dir)
    zpath = os.path.join(dist, f'ia-pdf-md-ia-{version}-firefox.zip')
    if os.path.exists(zpath):
        os.remove(zpath)
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for base, _, files in os.walk(out_dir):
            for f in sorted(files):
                full = os.path.join(base, f)
                z.write(full, os.path.relpath(full, out_dir))
    print(f'Creado {os.path.relpath(zpath, ROOT)}')


if __name__ == '__main__':
    main()
