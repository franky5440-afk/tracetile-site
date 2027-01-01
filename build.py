#!/usr/bin/env python3
"""Generate the Tracetile site (static HTML, no JS). Run: python3 build.py
All page text lives in this file; edit here, then re-run."""
import os

BASE = "https://franky5440-afk.github.io/tracetile-site/"
EMAIL = "franky5440@hotmail.com"
UPDATED = "2027-01-01"
VERSION = "1.0"
ROOT = os.path.dirname(os.path.abspath(__file__))

SITE = {
    "en": {
        "lang": "en", "name": "Tracetile",
        "nav": [("guide", "Guide"), ("support", "Support"), ("privacy", "Privacy")],
        "switch": "中文", "switch_lang": "zh-Hant",
        "meta": {
            "index": ("Tracetile: Trace Tile Art", "Trace one petal and watch the whole tile grow. Vintage floor tiles and iron window grilles to trace on iPhone, then keep as wallpapers, videos, prints and widgets."),
            "guide": ("User guide · Tracetile", "How to trace, pick colors, draw your own, add a window view, save images and videos, print, and use the widgets in Tracetile."),
            "support": ("Support · Tracetile", "Contact and common questions about Tracetile: restoring a purchase, what happens after the free trial, saving to Photos and more."),
            "privacy": ("Privacy policy · Tracetile", "Tracetile collects no data, has no account and does not go online. Your artwork and photos are never uploaded by the app."),
        },
    },
    "zh": {
        "lang": "zh-Hant", "name": "描花磚",
        "nav": [("guide", "使用說明"), ("support", "支援"), ("privacy", "隱私權")],
        "switch": "English", "switch_lang": "en",
        "meta": {
            "index": ("描花磚：老花磚與鐵窗花描線", "描一瓣，整片花磚跟著長出來。在 iPhone 上描老花磚和鐵窗花，描好的作品能存成桌布、短影片、明信片，也能放上桌面小工具。"),
            "guide": ("使用說明 · 描花磚", "描花磚怎麼描、怎麼選色、自己畫、加窗外風景、存圖片與影片、列印、放桌面小工具。"),
            "support": ("支援 · 描花磚", "描花磚的聯絡方式與常見問題：恢復購買、試用到期會怎樣、存不進相簿等。"),
            "privacy": ("隱私權政策 · 描花磚", "描花磚不收集資料、不用帳號、不連網，App 不會上傳你的作品和照片。"),
        },
    },
}

EN = {}
ZH = {}

EN["index"] = """
<h1>Tracetile: Trace Tile Art</h1>
<p class="meta">Vintage tiles and iron window grilles, traced on your iPhone.</p>
<p>Follow a faint line with your finger. The matching parts grow along with it, until you have a vintage floor tile that repeats into a whole wall, or an old iron window grille. No drawing skills needed: open it and start tracing.</p>
<ul>
<li><strong>Trace one petal, the rest follows.</strong> 12 tiles and 6 window grilles, all open from the start. Or draw a few strokes of your own and let the app grow the rest.</li>
<li><strong>Make it yours.</strong> Ready-made colors or your own, and a window view that puts a photo of your choice behind the lines.</li>
<li><strong>Take it with you.</strong> Wallpapers, social images, a short replay video, postcards, bookmarks, wrapping paper and Home Screen widgets.</li>
<li><strong>Made for iPhone Duo too.</strong> Half-open, you trace on the lower half while the whole wall or window grows on the upper half.</li>
</ul>
<p><strong>App Store:</strong> <a href="https://apps.apple.com/app/id6853592663">Download Tracetile on the App Store</a>. Free download, 7-day free trial, then a one-time US$2.99 unlock. No subscription.</p>
<p><a href="guide/">Read the user guide</a> · <a href="support/">Support</a> · <a href="privacy/">Privacy policy</a></p>
"""

ZH["index"] = """
<h1>描花磚：老花磚與鐵窗花描線</h1>
<p class="meta">在 iPhone 上描老花磚和鐵窗花。</p>
<p>順著淡色的線描，對稱的部分會一起長出來，最後變成一片能鋪滿整面牆的老花磚，或一扇老鐵窗。不用會畫畫，打開就能描。</p>
<ul>
<li><strong>描一瓣，其他跟著長。</strong>12 片花磚、6 片鐵窗花，一開始全部都能選。也可以自己畫幾筆，讓 App 幫你長完。</li>
<li><strong>配成你喜歡的樣子。</strong>有現成配色，也能自選顏色；還能開「窗外風景」，在線條後面放一張你挑的照片。</li>
<li><strong>帶得走。</strong>桌布、社群圖、重播描線的短影片、明信片、書籤、包裝紙，還有桌面小工具。</li>
<li><strong>iPhone Duo 也好用。</strong>半開時在下半面描，上半面同時看整面牆或窗景慢慢長出來。</li>
</ul>
<p><strong>App Store：</strong><a href="https://apps.apple.com/app/id6853592663">到 App Store 下載描花磚</a>。免費下載、7 天免費試用，之後一次付清 US$2.99 解鎖。沒有訂閱。</p>
<p><a href="guide/">看使用說明</a> · <a href="support/">支援</a> · <a href="privacy/">隱私權政策</a></p>
"""

EN["guide"] = """
<h1>User guide</h1>
<p class="meta">For Tracetile 1.0 on iPhone (iOS 18 or later).</p>

<h2>First time</h2>
<ol>
<li>Open Tracetile. The first screen reads “Try Tracetile free for 7 days”.</li>
<li>Tap <strong>Start 7-Day Free Trial</strong>. It costs nothing. (Or tap <strong>Buy Full Version Now</strong> to unlock it right away.)</li>
<li>You land on the tracing screen with the Four-Petal Lotus. Its center circle is already traced to show you how it looks.</li>
</ol>
<p>The tracing screen has a preview of the wall at the top, the big tile in the middle, and colors, patterns and buttons below. Scroll the lower part if you don't see everything. The buttons in the top bar open <strong>My Wall</strong> (grid icon), <strong>Freehand</strong> (scribble icon) and <strong>Settings</strong> (gear icon).</p>

<h2>Tracing</h2>
<ol>
<li>Put your finger on a faint line, hold, and move along it. Ink grows as far as you move. A tap alone leaves nothing.</li>
<li>Follow the line. If you cut across it or wander off, the ink stops; come back to the line and carry on.</li>
<li>One stroke traces one line. When a line is done, lift your finger before starting the next one.</li>
<li>Trace one part and the matching parts grow with it. A finished line is smoothed and colored in.</li>
<li>You can stop halfway and continue later. Your progress is saved.</li>
</ol>
<p>Buttons under the tile:</p>
<ul>
<li><strong>Undo</strong>: takes back your latest tracing.</li>
<li><strong>Start Over</strong>: clears the lines on an unfinished tile (it asks first). On a finished tile it starts a fresh one, and the finished one stays on your wall.</li>
<li><strong>Finish for Me</strong>: completes the remaining lines for you.</li>
</ul>
<p>Choose another pattern from the row of small pictures. One of them is marked <strong>Today</strong> and sits first; it changes daily, and nothing else is locked because of it.</p>
<p>You feel a light vibration while tracing and hear a sound when a line is done. Turn either off in Settings. Sound follows your iPhone's silent setting.</p>
<h3>Apple Pencil</h3>
<p>Apple Pencil (USB-C) works on <strong>iPhone Duo only</strong>, on both the inner and outer screens. Other iPhones don't support Apple Pencil. While you use the Pencil, your fingers and palm are ignored.</p>

<h2>Colors</h2>
<ol>
<li>Tiles have three color sets: <strong>Old House</strong>, <strong>Seaport</strong> and <strong>Persimmon</strong>. Window grilles have <strong>Dusk</strong>, <strong>Clear Day</strong> and <strong>Early Morning</strong>.</li>
<li>Tap <strong>Custom</strong> to pick your own colors, starting from the set you are on.</li>
<li>Tiles: <strong>Petals</strong>, <strong>Leaves</strong>, <strong>Accents</strong>, <strong>Fine leaves</strong>, <strong>Lines</strong>, <strong>Background</strong> and <strong>Wall</strong>. Grilles: <strong>Grille</strong>, <strong>Sky top</strong>, <strong>Sky middle</strong>, <strong>Sky bottom</strong> and <strong>Wall</strong>.</li>
</ol>
<p>Each artwork remembers its own colors. Switching back to a ready-made set does not lose your custom colors.</p>

<h2>Freehand: draw your own</h2>
<ol>
<li>Tap the scribble icon in the top bar to open <strong>Freehand</strong>.</li>
<li>Draw a few strokes anywhere. Each stroke repeats around the tile and is smoothed: closed shapes become petals, other lines become vines with leaves.</li>
<li>Tap <strong>Grow it for me</strong>. Flowers, leaves and shapes fill the empty space.</li>
<li>Tap <strong>Grow another way</strong> to get a different arrangement from the same strokes.</li>
</ol>
<p>Switch between <strong>Mirror</strong> and <strong>Pinwheel</strong> to change how strokes repeat. <strong>Undo</strong> removes a stroke, <strong>Clear</strong> erases this tile's strokes, <strong>New tile</strong> starts another one, and <strong>Take It With You</strong> goes to images, video and print.</p>

<h2>My Wall</h2>
<p>Finished pieces are collected in <strong>My Wall</strong>. Tap one to see it large and as a whole wall, change its colors, tap <strong>Take It With You</strong>, tap <strong>Open in Tracing</strong> to go back to it, or tap <strong>Delete</strong> (it asks first; a deleted piece cannot be recovered).</p>

<h2>Window view</h2>
<p>Window view turns your lines into a raised window frame with a scene behind it. It is off until you choose it.</p>
<ol>
<li>Open a piece, tap <strong>Take It With You</strong>, and stay on the <strong>Image</strong> tab.</li>
<li>Under <strong>Effect</strong>, tap <strong>Window view</strong>. (<strong>As traced</strong> turns it off.)</li>
<li>Tap <strong>Choose a photo</strong>. Without a photo you see a sample view. Tracetile gets only the photo you pick.</li>
<li>Drag on the preview to move the photo, and pinch or use <strong>Photo zoom</strong> to enlarge it. <strong>Choose another photo</strong> and <strong>Remove photo</strong> are there too.</li>
<li>Pick a <strong>Frame color</strong>: <strong>Wood</strong>, <strong>White paint</strong>, <strong>Dark green</strong>, <strong>Black iron</strong> or <strong>Custom</strong>. For tiles you can also pick <strong>Glass</strong>: <strong>Clear</strong> or <strong>Colored</strong>.</li>
<li>Under <strong>Arrangement</strong>, choose <strong>One window</strong> on a wall, or <strong>All window</strong>.</li>
</ol>

<h2>Save images</h2>
<ol>
<li>On the <strong>Image</strong> tab, choose a <strong>Size</strong>: <strong>Phone wallpaper</strong>, <strong>Story</strong>, <strong>Post</strong> or <strong>Single tile</strong>.</li>
<li>For the first three, choose an <strong>Arrangement</strong> (<strong>Half wall</strong> or <strong>Full wall</strong>; with window view or a grille, <strong>One window</strong> or <strong>All window</strong>), a <strong>Tile size</strong> (<strong>Large</strong>, <strong>Medium</strong>, <strong>Small</strong>) and which <strong>Patterns</strong> to use: <strong>This one only</strong>, or a mix of the pieces you have finished.</li>
<li>Turn on <strong>Add the date</strong> if you like.</li>
<li>Tap <strong>Save to Photos</strong> or <strong>Share</strong>. To save, Tracetile asks only for permission to add photos.</li>
</ol>
<p>The clock you see on the wallpaper preview is just a guide; it is not saved into the picture. To use the image as your wallpaper, save it, then set it from the iPhone's Photos or Settings app.</p>

<h2>Replay video</h2>
<ol>
<li>On the <strong>Video</strong> tab, tap <strong>Make video</strong>.</li>
<li>Keep the app open until it finishes. You can tap <strong>Cancel</strong> to stop.</li>
<li>Play it, then tap <strong>Save to Photos</strong> or <strong>Share</strong>.</li>
</ol>
<p>The clip is about 8–12 seconds with sound and replays your strokes in the order you traced them. Parts done with <strong>Finish for Me</strong> are drawn with standard strokes.</p>

<h2>Print</h2>
<ol>
<li>On the <strong>Print</strong> tab, choose <strong>Postcard</strong> (148 × 100 mm, with <strong>Front</strong> and <strong>Back</strong>), <strong>Bookmark</strong> (50 × 150 mm) or <strong>Wrapping paper</strong>.</li>
<li>For wrapping paper, choose A4 or Letter and a <strong>Tile width</strong> of 3, 4 or 5 cm.</li>
<li>Tap <strong>Print</strong> to open the iPhone print screen, or <strong>Share PDF</strong>.</li>
</ol>
<p>Pages are meant to print at actual size. Patterns and window view follow your choices on the <strong>Image</strong> tab.</p>

<h2>Home Screen widgets</h2>
<ol>
<li>Touch and hold an empty spot on your Home Screen and open the option to add a widget.</li>
<li>Search for Tracetile, pick small, medium or large, and add it.</li>
<li>To change it, touch and hold the widget and edit it: choose the <strong>Artwork</strong> (<strong>Latest Finished</strong> by default) and the <strong>Look</strong>: <strong>Tile Wall</strong> or <strong>Window View</strong>.</li>
</ol>
<p>With nothing finished yet, the widget shows today's tile as line art. Tap a widget to open it in the app.</p>

<h2>iPhone Duo</h2>
<p>On iPhone Duo (iOS 27.1 or later), Tracetile adapts to how the phone is folded. Other iPhones are not affected.</p>
<ul>
<li><strong>Half-open:</strong> trace on the lower half while the whole wall or window view grows on the upper half. No buttons sit on the fold.</li>
<li><strong>Fully open, upright:</strong> the wall is above and a larger tile below.</li>
<li><strong>Fully open, sideways:</strong> trace on the left; the wall and colors are on the right.</li>
<li><strong>Closed:</strong> the same one-column layout as a regular iPhone.</li>
</ul>
<p>Changing posture keeps your half-traced line, pattern, colors and export choices.</p>

<h2>Free trial and the full version</h2>
<ul>
<li>Free download with a 7-day free trial that includes every feature.</li>
<li>Then a one-time US$2.99 purchase unlocks the full version. No subscription, and nothing is charged automatically. The app shows the price for your country.</li>
<li>After the trial, the full version is needed to trace new patterns, draw your own, make new images, videos or PDFs, and change the colors or window view of earlier pieces.</li>
<li>Still available: <strong>My Wall</strong>, Home Screen widgets and <strong>Settings</strong>. A tile you are in the middle of tracing when the trial ends can still be finished.</li>
</ul>
"""

ZH["guide"] = """
<h1>使用說明</h1>
<p class="meta">適用描花磚 1.0，iPhone（iOS 18 以上）。</p>

<h2>第一次使用</h2>
<ol>
<li>打開描花磚，第一個畫面寫著「免費試用描花磚 7 天」。</li>
<li>按<strong>開始 7 天免費試用</strong>，不用花錢。（想直接解鎖的話，按<strong>直接買完整版</strong>。）</li>
<li>進到描的畫面，第一片是「四瓣蓮」，中心圓已經先描好，讓你知道描完長什麼樣。</li>
</ol>
<p>描的畫面上方是整面牆的預覽，中間是大磚，下面是配色、圖樣和按鈕；看不到的部分往上滑。畫面最上面的圖示可以打開<strong>我的牆</strong>（格子）、<strong>自己畫</strong>（塗鴉線條）和<strong>設定</strong>（齒輪）。</p>

<h2>怎麼描</h2>
<ol>
<li>手指放在淡色的線上，按住，順著線移動。走多少，墨就長多少。只點一下不會出墨。</li>
<li>要照著線描才會出墨。橫著切過去或離線太遠，墨會停；回到線上可以接著描。</li>
<li>一筆描一條線。描完一條，手指放開再描下一條。</li>
<li>描一瓣，對稱的部分會一起長出來。描完的線會修順、上色。</li>
<li>描到一半可以停，之後接著描，進度會存下來。</li>
</ol>
<p>磚下面的按鈕：</p>
<ul>
<li><strong>退一筆</strong>：收回剛剛描的。</li>
<li><strong>重描</strong>：清掉沒描完那片的線（會先問你）。已經描完的那片，會開一張新的，描好的那件仍留在牆上。</li>
<li><strong>幫我描完</strong>：剩下的線幫你描完。</li>
</ul>
<p>要換圖樣，從下面那排小圖挑。標著<strong>今天</strong>的那片排在最前面，每天換一片，其他片不會因此鎖住。</p>
<p>描的時候有很輕的震動，描完一條有聲音；兩個都能在設定裡關掉。聲音跟著 iPhone 的靜音設定。</p>
<h3>Apple Pencil</h3>
<p>Apple Pencil（USB-C）<strong>只有 iPhone Duo 支援</strong>，內外螢幕都能用；其他 iPhone 不支援 Apple Pencil。用筆的時候，手指和手掌的觸碰會忽略。</p>

<h2>選顏色</h2>
<ol>
<li>花磚有三組配色：<strong>老宅</strong>、<strong>海口</strong>、<strong>熟柿</strong>。鐵窗花是<strong>傍晚</strong>、<strong>晴天</strong>、<strong>清晨</strong>。</li>
<li>按<strong>自選</strong>可以自己挑色，從目前這組開始改。</li>
<li>花磚可改<strong>花瓣</strong>、<strong>葉子</strong>、<strong>點綴</strong>、<strong>細葉</strong>、<strong>線條</strong>、<strong>底色</strong>、<strong>牆面</strong>；鐵窗花可改<strong>鐵窗花</strong>、<strong>天空上</strong>、<strong>天空中</strong>、<strong>天空下</strong>、<strong>牆面</strong>。</li>
</ol>
<p>每件作品記得自己的顏色。切回現成配色，不會弄丟你調過的自選色。</p>

<h2>自己畫</h2>
<ol>
<li>按畫面上方的塗鴉線條圖示，打開<strong>自己畫</strong>。</li>
<li>在磚上隨便畫幾筆。每一筆會對稱地長滿整片並修順：圍起來的變花瓣，其他變成帶葉子的藤蔓。</li>
<li>按<strong>幫我長完</strong>，空的地方會補上花、葉和圖形。</li>
<li>按<strong>換一種長法</strong>，同樣的筆畫換另一種長法。</li>
</ol>
<p>用<strong>鏡射</strong>和<strong>風車</strong>切換筆畫重複的方式。<strong>退一筆</strong>收回一筆，<strong>重畫</strong>清掉這一張的筆畫，<strong>新的一張</strong>另外開一張，<strong>帶走</strong>可以做圖片、影片和列印。</p>

<h2>我的牆</h2>
<p>完成的作品收在<strong>我的牆</strong>。點一件可以看大圖和貼滿整面牆的樣子、換顏色、按<strong>帶走</strong>、按<strong>到描線頁看這片</strong>回去接著看，或按<strong>刪除</strong>（會先問你，刪了就找不回來）。</p>

<h2>窗外風景</h2>
<p>「窗外風景」會把描的線變成立體的窗框，後面放一片風景。預設是關的，要自己選。</p>
<ol>
<li>打開一件作品，按<strong>帶走</strong>，停在<strong>圖片</strong>分頁。</li>
<li>在<strong>效果</strong>按<strong>窗外風景</strong>。（按<strong>原本的樣子</strong>就關掉。）</li>
<li>按<strong>選一張風景照</strong>。沒選照片時看到的是示意風景。描花磚只拿得到你挑的那一張。</li>
<li>在預覽上拖曳移動照片，兩指放大或用<strong>照片放大</strong>調整。也可以<strong>換一張照片</strong>或<strong>移除照片</strong>。</li>
<li>挑<strong>窗框顏色</strong>：<strong>木頭</strong>、<strong>白漆</strong>、<strong>墨綠</strong>、<strong>黑鐵</strong>或<strong>自選</strong>。花磚還能選<strong>玻璃</strong>：<strong>透明</strong>或<strong>彩色</strong>。</li>
<li>在<strong>擺法</strong>選<strong>牆上一扇窗</strong>或<strong>整張都是窗</strong>。</li>
</ol>

<h2>存圖片</h2>
<ol>
<li>在<strong>圖片</strong>分頁選<strong>尺寸</strong>：<strong>手機桌布</strong>、<strong>限時動態</strong>、<strong>貼文</strong>或<strong>單片磚</strong>。</li>
<li>前三種可以再選<strong>擺法</strong>（<strong>半牆磚</strong>或<strong>整面鋪滿</strong>；開了窗外風景或是鐵窗花時，是<strong>牆上一扇窗</strong>或<strong>整張都是窗</strong>）、<strong>磚的大小</strong>（<strong>大</strong>、<strong>中</strong>、<strong>小</strong>），以及<strong>用哪些圖樣</strong>：<strong>只用這片</strong>，或混搭你完成過的作品。</li>
<li>想加日期就打開<strong>加上日期</strong>。</li>
<li>按<strong>存到相簿</strong>或<strong>分享</strong>。存檔時，描花磚只要求「新增照片」的權限。</li>
</ol>
<p>桌布預覽上的時鐘只是讓你對位置，不會存進圖片。要當桌布，先存起來，再到 iPhone 的「照片」或「設定」裡設定。</p>

<h2>描線短影片</h2>
<ol>
<li>在<strong>影片</strong>分頁按<strong>產生影片</strong>。</li>
<li>完成前請不要離開 App。要停可以按<strong>取消</strong>。</li>
<li>看過之後，按<strong>存到相簿</strong>或<strong>分享</strong>。</li>
</ol>
<p>影片約 8～12 秒、有聲音，照你描的筆順重播。用<strong>幫我描完</strong>的部分會用標準筆跡畫。</p>

<h2>列印</h2>
<ol>
<li>在<strong>列印</strong>分頁選<strong>明信片</strong>（148 × 100 公釐，有<strong>正面</strong>和<strong>背面</strong>）、<strong>書籤</strong>（50 × 150 公釐）或<strong>包裝紙</strong>。</li>
<li>包裝紙可選 A4 或 Letter，<strong>磚的寬度</strong>可選 3、4、5 公分。</li>
<li>按<strong>列印</strong>打開 iPhone 的列印畫面，或按<strong>分享 PDF</strong>。</li>
</ol>
<p>照實際尺寸列印。圖樣與窗外風景跟<strong>圖片</strong>分頁的選擇一樣。</p>

<h2>桌面小工具</h2>
<ol>
<li>在主畫面空白處長按，找到加入小工具的選項。</li>
<li>搜尋 Tracetile，選小、中或大，加到主畫面。</li>
<li>要換內容，長按小工具進入編輯：選<strong>作品</strong>（預設是<strong>最新完成的</strong>）和<strong>樣子</strong>：<strong>磚牆</strong>或<strong>窗景</strong>。</li>
</ol>
<p>還沒有完成的作品時，小工具顯示今天這片的線稿。點小工具會打開 App 到對應的地方。</p>

<h2>iPhone Duo</h2>
<p>在 iPhone Duo（iOS 27.1 以上）上，描花磚會依手機折起來的角度調整版面。其他 iPhone 不受影響。</p>
<ul>
<li><strong>半開：</strong>在下半面描，上半面同時看整面牆或窗景隨著筆長出來。按鈕會避開摺線。</li>
<li><strong>全開、直拿：</strong>牆在上面，下面是放大的磚。</li>
<li><strong>全開、橫拿：</strong>左邊描，右邊是牆和配色。</li>
<li><strong>闔上：</strong>跟一般 iPhone 一樣的單欄版面。</li>
</ul>
<p>切換姿勢時，描到一半的線、選的圖樣、配色和帶走頁的設定都不會重置。</p>

<h2>免費試用與完整版</h2>
<ul>
<li>免費下載，有 7 天免費試用，試用期間全部功能都能用。</li>
<li>之後一次付清 US$2.99 解鎖完整版。沒有訂閱，也不會自動扣款。App 裡顯示的是你所在地區的價格。</li>
<li>試用到期後，要有完整版才能：描新的圖樣、自己畫、產生新的圖片、影片或 PDF、替舊作品換色、改窗外風景。</li>
<li>照常可用：<strong>我的牆</strong>、桌面小工具、<strong>設定</strong>。到期時正在描的那片，可以描完。</li>
</ul>
"""

EN["support"] = """
<h1>Support</h1>
<p>Need help? Email <a href="mailto:%(mail)s">%(mail)s</a>. Please include your iPhone model, iOS version and what you were trying to do.</p>
<p>Most questions are answered in the <a href="../guide/">user guide</a>.</p>
<h2>Common questions</h2>
<h3>How do I restore my purchase?</h3>
<ol>
<li>Sign in with the same Apple account you bought with.</li>
<li>Open Tracetile, tap the gear icon for <strong>Settings</strong>, then <strong>Restore Purchases</strong>.</li>
</ol>
<p><strong>Restore Purchases</strong> is also on the first screen and on the “Your trial has ended” screen.</p>
<h3>What happens when the free trial ends?</h3>
<p>The full version is needed to trace new patterns, draw your own, make new images, videos or PDFs, and change the colors or window view of earlier pieces. <strong>My Wall</strong>, widgets and <strong>Settings</strong> keep working, and a tile you are in the middle of tracing can still be finished. When you try something locked, a screen offers <strong>Buy Full Version</strong>, <strong>Restore Purchases</strong> or <strong>Not Now</strong>.</p>
<h3>Will I be charged automatically?</h3>
<p>No. The trial is free and does not turn into a payment. You pay only if you choose to buy the full version, once. There is no subscription.</p>
<h3>It says it can't connect to the App Store</h3>
<p>Check your internet connection and tap <strong>Try Again</strong>. This is only about loading the price and purchases through Apple.</p>
<h3>No ink appears when I touch the tile</h3>
<p>A tap leaves nothing. Hold on a faint line and move along it. After finishing a line, lift your finger before the next one.</p>
<h3>Can I use Apple Pencil?</h3>
<p>Only on iPhone Duo, with Apple Pencil (USB-C). Other iPhones don't support it.</p>
<h3>I can't save to Photos</h3>
<p>You may have declined the permission. Tap <strong>Open Settings</strong> and allow Tracetile to add photos, or tap <strong>Share</strong> instead.</p>
<h3>Are my photos uploaded?</h3>
<p>No. The app never uploads the photo you pick for the window view. You can remove it at any time, even after the trial ends. See the <a href="../privacy/">privacy policy</a>.</p>
<h3>Can I use it on iPad or sync between phones?</h3>
<p>No. Tracetile is for iPhone only, and has no account or sync.</p>
<h3>How do I delete my artwork?</h3>
<p>Open <strong>My Wall</strong>, tap a piece, then <strong>Delete</strong>. Its window photo is deleted with it. Deleting the app removes everything stored in it; pictures and videos you already saved to Photos stay there.</p>
"""

ZH["support"] = """
<h1>支援</h1>
<p>需要協助嗎？請寄信到 <a href="mailto:%(mail)s">%(mail)s</a>，信裡請附上你的 iPhone 機型、iOS 版本，以及你想做什麼。</p>
<p>大部分的問題都能在<a href="../guide/">使用說明</a>找到答案。</p>
<h2>常見問題</h2>
<h3>怎麼恢復購買？</h3>
<ol>
<li>用當初購買的同一個 Apple 帳號登入。</li>
<li>打開描花磚，按齒輪圖示進<strong>設定</strong>，再按<strong>恢復購買</strong>。</li>
</ol>
<p>第一個畫面和「試用已結束」的畫面上也有<strong>恢復購買</strong>。</p>
<h3>試用到期會怎樣？</h3>
<p>要有完整版才能：描新的圖樣、自己畫、產生新的圖片、影片或 PDF、替舊作品換色、改窗外風景。<strong>我的牆</strong>、桌面小工具、<strong>設定</strong>照常能用，到期時正在描的那片可以描完。按到被鎖的功能時，會出現畫面讓你選<strong>購買完整版</strong>、<strong>恢復購買</strong>或<strong>先不要</strong>。</p>
<h3>會自動扣款嗎？</h3>
<p>不會。試用是免費的，到期不會變成收費。只有你自己按購買完整版才會付款，而且只付一次，沒有訂閱。</p>
<h3>畫面寫著無法連線到 App Store</h3>
<p>請確認網路，再按<strong>重試</strong>。這只跟透過 Apple 讀取價格和購買有關。</p>
<h3>手指碰了磚，卻沒有墨</h3>
<p>點一下不會出墨。請按住淡色的線，順著線移動。描完一條後，手指放開再描下一條。</p>
<h3>可以用 Apple Pencil 嗎？</h3>
<p>只有 iPhone Duo 可以，要用 Apple Pencil（USB-C）。其他 iPhone 不支援。</p>
<h3>存不進相簿</h3>
<p>可能是之前沒有允許權限。按<strong>前往設定</strong>，允許描花磚新增照片，或改用<strong>分享</strong>。</p>
<h3>我的照片會上傳嗎？</h3>
<p>不會。App 不會上傳你為窗外風景選的照片，隨時可以移除，試用到期後也可以。請看<a href="../privacy/">隱私權政策</a>。</p>
<h3>可以用在 iPad，或在兩支手機間同步嗎？</h3>
<p>不行。描花磚只有 iPhone 版，沒有帳號，也沒有同步。</p>
<h3>怎麼刪掉作品？</h3>
<p>打開<strong>我的牆</strong>，點那件作品，按<strong>刪除</strong>，它的窗景照片會一起刪掉。刪除 App 會清掉 App 裡存的所有東西；已經存到相簿的圖片和影片會留在相簿。</p>
"""

EN["privacy"] = """
<h1>Privacy policy</h1>
<p class="meta">Last updated %(date)s</p>
<h2>The short version</h2>
<p>Tracetile doesn't collect any data. There is no account, no analytics, no ads and no third-party code, and the app does not send anything over the internet.</p>
<h2>What is stored on your iPhone</h2>
<p>Your artwork (including the strokes used to replay it), your colors and settings, and any photo you pick for the window view are stored on your iPhone. We can't see them. A window photo is removed when you tap Remove photo, delete that artwork, or delete the app. If you back up your iPhone with iCloud or a computer, Apple's backup may include app data.</p>
<h2>Photos, sharing and printing</h2>
<p>You pick a photo with Apple's photo picker, so Tracetile receives only that photo and does not ask to see your library. To save a picture or video, it asks only for permission to add to your library. When you choose Share or Print, the file goes to the app, person or printer you select.</p>
<h2>Links</h2>
<p>The guide, support and privacy links in Settings open in your web browser.</p>
<h2>Purchases</h2>
<p>Purchases, including the free trial, are handled by Apple through the App Store. We don't receive your payment details or your Apple account information.</p>
<h2>Children</h2>
<p>Tracetile doesn't collect data from anyone, including children.</p>
<h2>Changes</h2>
<p>If this policy changes, the new version will be posted on this page with a new date.</p>
<h2>Contact</h2>
<p>Questions? Email <a href="mailto:%(mail)s">%(mail)s</a>.</p>
"""

ZH["privacy"] = """
<h1>隱私權政策</h1>
<p class="meta">最後更新 %(date)s</p>
<h2>重點先說</h2>
<p>描花磚不收集任何資料。沒有帳號、沒有分析工具、沒有廣告、沒有第三方程式碼，App 也不會透過網路傳送任何東西。</p>
<h2>存在你 iPhone 上的東西</h2>
<p>你的作品（包含重播用的筆順）、顏色與設定，以及你為窗外風景挑的照片，都存在你的 iPhone 上，我們看不到。按「移除照片」、刪掉那件作品或刪除 App，窗景照片就會刪掉。如果你用 iCloud 或電腦備份 iPhone，Apple 的備份可能包含 App 的資料。</p>
<h2>照片、分享與列印</h2>
<p>挑照片用的是 Apple 的照片挑選畫面，描花磚只會拿到你挑的那一張，不會要求看整個相簿。存圖片或影片時，只要求「新增到相簿」的權限。按分享或列印時，檔案會交給你選的 App、對象或印表機。</p>
<h2>連結</h2>
<p>設定裡的說明書、支援、隱私權政策連結，會用網頁瀏覽器打開。</p>
<h2>購買</h2>
<p>購買（包含免費試用）由 Apple 透過 App Store 處理。我們拿不到你的付款資料，也拿不到你的 Apple 帳號資料。</p>
<h2>兒童</h2>
<p>描花磚不向任何人收集資料，包括兒童。</p>
<h2>變更</h2>
<p>如果這份政策有變動，新版會連同新的日期貼在這一頁。</p>
<h2>聯絡我們</h2>
<p>有問題嗎？請寄信到 <a href="mailto:%(mail)s">%(mail)s</a>。</p>
"""

CONTENT = {"en": EN, "zh": ZH}

# 老花磚調性：灰綠、磚紅、奶油白。
CSS = """:root { --green:#5F7F6D; --brick:#A8452F; --accent:#97391F; --ink:#2C2A25; --paper:#F7F1E1; --soft:#625E52; --card:#EBE5D0; }
@media (prefers-color-scheme: dark) { :root { --green:#8FB29E; --brick:#D97A5E; --accent:#EF9C80; --ink:#EFE9D8; --paper:#1C211E; --soft:#B3AE9E; --card:#29302B; } }
* { box-sizing: border-box; }
body { margin:0; background:var(--paper); color:var(--ink); font:17px/1.7 -apple-system, BlinkMacSystemFont, "PingFang TC", "Noto Sans TC", "Helvetica Neue", Arial, sans-serif; overflow-wrap:break-word; }
body::before { content:""; display:block; height:12px; background:repeating-linear-gradient(90deg, var(--green) 0 24px, var(--card) 24px 28px, var(--brick) 28px 52px, var(--card) 52px 56px); }
main { max-width:720px; margin:0 auto; padding:24px 16px 64px; }
header { display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; margin-bottom:28px; padding-bottom:14px; border-bottom:2px solid var(--green); }
header a.brand { background:var(--brick); color:var(--paper); font-weight:800; font-size:20px; text-decoration:none; padding:2px 12px; border-radius:4px; }
nav { display:flex; flex-wrap:wrap; gap:4px 14px; }
nav a { color:var(--soft); }
h1 { font-size:32px; line-height:1.25; margin:0 0 8px; }
h2 { font-size:22px; line-height:1.35; margin:34px 0 8px; padding-left:10px; border-left:6px solid var(--green); }
h3 { font-size:18px; margin:22px 0 4px; }
p.meta { color:var(--soft); margin-top:0; }
a { color:var(--accent); }
li { margin:6px 0; }
footer { margin-top:48px; padding-top:12px; border-top:2px solid var(--card); color:var(--soft); font-size:14px; }
"""

LLMS = """# Tracetile: Trace Tile Art（描花磚：老花磚與鐵窗花描線）

> Tracetile is an iPhone app for tracing vintage floor tiles and old iron window grilles: trace one part and the symmetrical parts grow with it. It is for people who don't draw and want a few calm minutes. Finished pieces can become wallpapers, images, short replay videos, printable PDFs and Home Screen widgets. Free download, 7-day free trial, then a one-time US$2.99 unlock. No subscription, no ads, no account and no data collection. Interface languages: English and Traditional Chinese.

- App Store: https://apps.apple.com/app/id6853592663
- Pricing: Free download, 7-day free trial, then one-time US$2.99 unlock
- Last updated: %(date)s, version %(ver)s
- Platform: iPhone, iOS 18 or later. On iPhone Duo (iOS 27.1 or later) it adapts to the fold: half-open shows tracing on the lower half and the growing wall or window on the upper half; fully open shows a larger layout.
- Data: stored on the device, never uploaded by the app; no account; no network access by the app (purchases are handled by Apple)
- How to trace: hold on a faint line and follow it; a tap leaves no ink; one stroke is one line; lift your finger before the next; buttons are Undo, Start Over, Finish for Me
- Patterns: 12 tiles and 6 iron window grilles, all available from the start; one is marked Today and changes daily
- Freehand: draw strokes, tap Grow it for me, or Grow another way; Mirror or Pinwheel repetition
- Colors: three ready-made sets or Custom colors for each part
- Window view: optional, puts a chosen photo behind the lines; set in Take It With You > Image > Effect
- Export: Phone wallpaper, Story, Post, Single tile images; 8-12 second replay video with sound; PDF postcard, bookmark and A4/Letter wrapping paper
- Widgets: small, medium and large Home Screen widgets
- Apple Pencil: iPhone Duo only, with Apple Pencil (USB-C)
- After the trial: tracing new patterns, Freehand, making new images, videos or PDFs, and recoloring earlier pieces need the full version; My Wall, widgets and Settings keep working; a tile being traced when the trial ends can be finished; nothing is charged automatically
- Restore purchases: Settings > Restore Purchases (also on the trial and purchase screens)
- Not supported: iPad, Apple Watch, Apple Pencil on other iPhones, accounts, cloud sync, social feed or rankings, subscriptions, ads, AI image generation, photo editing, Lock Screen widgets

## Docs
- [User guide](%(base)sguide/)
- [Support](%(base)ssupport/)
- [Privacy policy](%(base)sprivacy/)

## 中文
- [使用說明](%(base)szh/guide/)
- [支援](%(base)szh/support/)
- [隱私權政策](%(base)szh/privacy/)
"""


def page_path(lang, key):
    base = "zh/" if lang == "zh" else ""
    return base + ("" if key == "index" else key + "/")


def url(lang, key):
    return BASE + page_path(lang, key)


def render(lang, key):
    s = SITE[lang]
    up = "../" * page_path(lang, key).count("/")

    def rel(l, k):
        return (up + page_path(l, k)) or "./"

    nav = "".join('<a href="%s">%s</a>' % (rel(lang, k), t) for k, t in s["nav"])
    other = "en" if lang == "zh" else "zh"
    nav += '<a href="%s" lang="%s">%s</a>' % (rel(other, key), s["switch_lang"], s["switch"])
    title, desc = s["meta"][key]
    body = CONTENT[lang][key].replace("%(mail)s", EMAIL).replace("%(date)s", UPDATED)
    updated = ("最後更新 " if lang == "zh" else "Last updated ") + UPDATED
    return """<!DOCTYPE html>
<html lang="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<link rel="alternate" hreflang="en" href="%s">
<link rel="alternate" hreflang="zh-Hant" href="%s">
<link rel="stylesheet" href="%sstyle.css">
</head>
<body>
<main>
<header><a class="brand" href="%s">%s</a><nav>%s</nav></header>%s
<footer>&copy; 2026 Tzu-Yang Lin · %s</footer>
</main>
</body>
</html>
""" % (s["lang"], title, desc, url(lang, key), url("en", key), url("zh", key), up,
       rel(lang, "index"), s["name"], nav, body, updated)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    keys = ["index", "guide", "support", "privacy"]
    for lang in ("en", "zh"):
        for k in keys:
            write(os.path.join(page_path(lang, k), "index.html"), render(lang, k))
    write("style.css", CSS)
    write("llms.txt", LLMS % {"date": UPDATED, "ver": VERSION, "base": BASE})
    rows = []
    for k in keys:
        for lang in ("en", "zh"):
            rows.append('  <url><loc>%s</loc><xhtml:link rel="alternate" hreflang="en" href="%s"/><xhtml:link rel="alternate" hreflang="zh-Hant" href="%s"/></url>'
                        % (url(lang, k), url("en", k), url("zh", k)))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(rows) + "\n</urlset>\n")
    write("README.md", "# tracetile-site\n\nUser guide, support and privacy policy for the Tracetile iPhone app. Plain HTML, no JavaScript, no analytics, no cookies. Generated by `build.py` (run `python3 build.py`; edit text there, not in the HTML).\n")


if __name__ == "__main__":
    main()
