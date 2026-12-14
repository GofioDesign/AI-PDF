# Descripción única multilingüe para pegar en todos los idiomas de la ficha.
# Límite: 10.000 caracteres (el usuario vio que la consola no admite más el 14-12-2026); se comprueba al generar.
# Español e inglés en versión compacta; el resto, un párrafo por idioma.
#   python3 tools/store_combined.py  -> store/descripcion-combinada.txt
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from store_descriptions import REPO, INTRO, FREE, SHOTS_URL

LIMIT = 10000
SITES_URL = REPO + '#funciona-con'

ES = f"""Guarda en PDF o imprime tus conversaciones con cualquier IA en una vista limpia y fácil de leer: sin menús, botones ni barras laterales. {INTRO['es']} {FREE['es']}

FUNCIONA CON
• ChatGPT, Claude, Gemini y otros asistentes de IA. Lista completa: {SITES_URL}
• Cualquier otra web (imprime el contenido principal) o solo el texto que selecciones.

QUÉ OBTIENES
• Preguntas y respuestas en orden, también en chats largos que la web carga a trozos.
• Código resaltado con el nombre del lenguaje, tablas, listas, enlaces, imágenes y fórmulas.
• Los artefactos de Claude que tengas abiertos: documentos, páginas y diseños.
• Markdown: descarga el .md o cópialo, con las mismas opciones que el PDF.
• Índice con enlaces al principio del PDF y del .md.
• Un PDF siempre claro, aunque uses el tema oscuro.

EN PRUEBAS
• Un .zip con el .md, las imágenes, los diseños y los artefactos.
• Pasar el chat a otra IA con el botón «Pegar aquí el chat»; nunca se envía nada sin ti.
• Otras ramas del chat y proyectos de Claude Code, eligiendo qué hilos incluir.
Ver capturas: {SHOTS_URL.format(lang='es')}

AJUSTES
Título editable, ocultar tus mensajes, quién habla, modo compacto, tamaño de letra, tema oscuro en pantalla y crédito al pie que puedes quitar.

CÓMO SE USA
Fija la extensión en la barra, abre la conversación y pulsa el icono (o Alt+Shift+P). Revisa la vista y pulsa «Imprimir / Guardar PDF».

PRIVACIDAD
Solo lee la pestaña cuando pulsas el icono. Todo se procesa en tu navegador: no envía tus conversaciones a ningún servidor ni usa analítica. Solo guarda tus preferencias y un contador de usos para invitarte, de vez en cuando, a valorarla o a donar. Al pasar un chat a otra IA, solo va a la web que eliges y no se envía hasta que tú lo envías.

Desarrollado por Gofio Design. Proyecto independiente, sin relación con los servicios mencionados."""

EN = f"""Save as PDF or print your conversations with any AI in a clean, readable view — no menus, buttons or sidebars. {INTRO['en']} {FREE['en']}

WORKS WITH
• ChatGPT, Claude, Gemini and other AI assistants. Full list: {SITES_URL}
• Any other website (prints the main content) or just the text you select.

WHAT YOU GET
• Prompts and answers in order, including long chats the site loads in chunks.
• Highlighted code with the language name, tables, lists, links, images and formulas.
• Claude artifacts you have open: documents, pages and designs.
• Markdown: download the .md or copy it, with the same options as the PDF.
• A clickable table of contents at the top of the PDF and the .md.
• A PDF that is always clean, even if you use dark mode.

IN TESTING
• A .zip with the .md, images, designs and artifacts.
• Pass the chat to another AI with the "Paste chat here" button; nothing is sent without you.
• Other chat branches and Claude Code projects, choosing which threads to include.
See screenshots: {SHOTS_URL.format(lang='en')}

SETTINGS
Editable title, hide your prompts, who is speaking, compact mode, font size, dark theme on screen and a footer credit you can remove.

HOW TO USE
Pin the extension, open the conversation and click the icon (or Alt+Shift+P). Check the view and click "Print / Save PDF".

PRIVACY
It only reads the tab when you click the icon. Everything is processed in your browser: no conversation is sent to any server and there are no analytics. It only stores your preferences and a usage counter to occasionally invite you to rate it or donate. When you pass a chat to another AI, it only goes to the site you choose and is not sent until you send it.

Made by Gofio Design. Independent project, not affiliated with any of the services mentioned."""

SHORT = [
 ('🇫🇷 Français', 'fr', "Enregistrez en PDF ou imprimez vos conversations avec n’importe quelle IA ou n’importe quel site, dans une vue épurée sans menus ni boutons. Code coloré, tableaux, images et formules ; conversations complètes, même longues. Tout est traité dans votre navigateur ; rien n’est envoyé à un serveur."),
 ('🇩🇪 Deutsch', 'de', "Speichern oder drucken Sie Gespräche mit jeder KI oder Website als PDF – in einer sauberen Ansicht ohne Menüs und Schaltflächen. Code mit Syntaxhervorhebung, Tabellen, Bilder und Formeln; vollständige Gespräche, auch lange. Alles wird im Browser verarbeitet; nichts wird an Server gesendet."),
 ('🇮🇹 Italiano', 'it', "Salva in PDF o stampa le conversazioni con qualsiasi IA o sito, in una vista pulita senza menu né pulsanti. Codice evidenziato, tabelle, immagini e formule; conversazioni complete, anche lunghe. Tutto avviene nel browser; nulla viene inviato a server."),
 ('🇧🇷 Português (Brasil)', 'pt_BR', "Salve em PDF ou imprima conversas com qualquer IA ou site, em uma visão limpa sem menus nem botões. Código destacado, tabelas, imagens e fórmulas; conversas completas, mesmo longas. Tudo é processado no navegador; nada é enviado a servidores."),
 ('🇵🇹 Português (Portugal)', 'pt_PT', "Guarde em PDF ou imprima conversas com qualquer IA ou site, numa vista limpa sem menus nem botões. Código realçado, tabelas, imagens e fórmulas; conversas completas, mesmo longas. Tudo é processado no navegador; nada é enviado para servidores."),
 ('🇳🇱 Nederlands', 'nl', "Sla gesprekken met elke AI of website op als pdf of druk ze af, in een strak overzicht zonder menu’s of knoppen. Code met syntaxismarkering, tabellen, afbeeldingen en formules; volledige gesprekken, ook lange. Alles gebeurt in je browser; er gaat niets naar een server."),
 ('🇵🇱 Polski', 'pl', "Zapisuj do PDF lub drukuj rozmowy z dowolną AI lub stroną w przejrzystym widoku bez menu i przycisków. Kod z podświetlaniem składni, tabele, obrazy i wzory; pełne rozmowy, także długie. Wszystko dzieje się w przeglądarce; nic nie jest wysyłane na serwer."),
 ('🇹🇷 Türkçe', 'tr', "Herhangi bir yapay zekâ veya sitedeki sohbetleri menü ve düğme olmadan temiz bir görünümde PDF olarak kaydedin veya yazdırın. Sözdizimi vurgulu kod, tablolar, görseller ve formüller; uzunlar dâhil eksiksiz sohbetler. Her şey tarayıcıda işlenir; hiçbir şey sunucuya gönderilmez."),
 ('🇷🇺 Русский', 'ru', "Сохраняйте в PDF или печатайте диалоги с любым ИИ или сайтом в чистом виде, без меню и кнопок. Код с подсветкой синтаксиса, таблицы, изображения и формулы; полные диалоги, даже длинные. Всё обрабатывается в браузере; ничего не отправляется на серверы."),
 ('🇯🇵 日本語', 'ja', "あらゆる AI やサイトの会話を、メニューやボタンのないすっきりした表示で PDF 保存・印刷できます。コードの色分け、表、画像、数式に対応し、長い会話も全体を取り込みます。処理はすべてブラウザ内で行われ、サーバーには何も送信されません。"),
 ('🇰🇷 한국어', 'ko', "모든 AI와 사이트의 대화를 메뉴나 버튼 없는 깔끔한 화면으로 PDF 저장하거나 인쇄하세요. 구문 강조 코드, 표, 이미지, 수식을 지원하며 긴 대화도 전체를 담습니다. 모든 처리는 브라우저에서 이루어지며 서버로 전송되지 않습니다."),
 ('🇨🇳 简体中文', 'zh_CN', "以简洁视图（无菜单和按钮）将任何 AI 或网站上的对话保存为 PDF 或打印。支持代码语法高亮、表格、图片和公式，长对话也能完整保存。所有处理均在浏览器中完成，不会发送到任何服务器。"),
 ('🇹🇼 繁體中文', 'zh_TW', "以簡潔檢視（無選單和按鈕）將任何 AI 或網站上的對話儲存為 PDF 或列印。支援程式碼語法醒目顯示、表格、圖片和公式，長對話也能完整保存。所有處理均在瀏覽器中完成，不會傳送到任何伺服器。"),
]

SEP = '\n\n————————————————————\n\n'
text = '🇪🇸 Español\n\n' + ES + SEP + '🇬🇧 English\n\n' + EN + SEP + \
       '\n\n'.join(f'{t}\n{p} {INTRO[c]} {FREE[c]}' for t, c, p in SHORT) + f'\n\n{REPO}'
assert len(text) <= LIMIT - 300, f'{len(text)} caracteres: supera {LIMIT} (con margen de 300)'
here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, '..', 'store', 'descripcion-combinada.txt'), 'w', encoding='utf-8').write(text)
print(len(text), 'caracteres (límite', LIMIT, ')')
