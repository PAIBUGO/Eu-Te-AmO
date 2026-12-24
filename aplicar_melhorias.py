from pathlib import Path
import shutil
from datetime import datetime

ROOT = Path(__file__).resolve().parent
FILES = [ROOT / "index.html", ROOT / "script.js", ROOT / "style.css"]

missing = [p.name for p in FILES if not p.exists()]
if missing:
    raise SystemExit(
        "Não encontrei: " + ", ".join(missing) +
        ". Coloque este arquivo na pasta principal do projeto, junto de index.html, script.js e style.css."
    )

html = (ROOT / "index.html").read_text(encoding="utf-8")
js = (ROOT / "script.js").read_text(encoding="utf-8")
css = (ROOT / "style.css").read_text(encoding="utf-8")


def replace_once(source: str, old: str, new: str, label: str) -> str:
    count = source.count(old)
    if count != 1:
        raise RuntimeError(f"Não apliquei '{label}': esperava encontrar o trecho uma vez, encontrei {count}.")
    return source.replace(old, new, 1)


# HTML: corrigir a estrutura da galeria/vídeo e refinar os textos e o rodapé.
html = replace_once(
    html,
    "<title>Oito meses  Pedro & Manu</title>",
    "<title>Oito meses | Pedro & Manu</title>",
    "título da página",
)

old_video = '''</section>

      </div>
      <div class="memory-video">
        <div class="section-kicker" style="margin:2px 4px 12px">um registro em movimento</div>
        <video controls playsinline preload="metadata" poster="assets/fotos/memoria-01.webp">
          <source src="assets/lembranca.mp4" type="video/mp4">
          Seu navegador não conseguiu reproduzir este vídeo.
        </video>
        <p>Porque algumas lembranças merecem ser vistas de novo, com calma, com carinho e com aquele sorriso bobo que aparece quando a gente percebe o quanto já viveu.</p>
      </div>
    </section>
<section>'''
new_video = '''</section>

    <section class="memory-video-section" aria-label="Vídeo de lembrança">
      <div class="memory-video" id="memory-video-card">
        <div class="section-kicker" style="margin:2px 4px 12px">um registro em movimento</div>
        <div class="video-frame">
          <video id="memory-video" controls playsinline preload="metadata" poster="assets/fotos/memoria-01.webp">
            <source src="assets/lembranca.mp4" type="video/mp4">
            Seu navegador não conseguiu reproduzir este vídeo.
          </video>
          <div class="video-fallback" id="video-fallback" hidden>
            <span class="video-fallback-mark">♡ · 08</span>
            <strong>Um registro que ainda merece ser revisto.</strong>
            <p>O vídeo original ainda não está disponível neste espaço. Quando o arquivo for incluído na página, ele poderá ser reproduzido aqui.</p>
          </div>
        </div>
        <p class="video-caption">Porque algumas lembranças merecem ser vistas de novo, com calma, com carinho e com aquele sorriso bobo que aparece quando a gente percebe o quanto já viveu.</p>
      </div>
    </section>
<section>'''
html = replace_once(html, old_video, new_video, "estrutura da galeria e do vídeo")

old_surprise = '''<div class="reveal" id="reveal-box"><strong>Nosso encontro vai ser no restaurante bauru 🍜</strong><p>Eu sei que você ainda não foi lá, eu tambem não quero escolher um lugar legal, tomar a iniciativa e dividir essa primeira experiência com você. Depois a gente dá a nossa nota, porque eu já conheço essa sua vontade de avaliar tudo direitinho. ❤️</p></div>'''
new_surprise = '''<div class="reveal" id="reveal-box"><strong>Nosso encontro vai ser no restaurante Bauru. 🍜</strong><p>Eu sei que você ainda não foi lá. Quero conhecer esse lugar com você: tomar a iniciativa, dividir essa primeira experiência e, depois, dar a nossa nota — porque eu já conheço sua vontade de avaliar tudo direitinho. ❤️</p></div>'''
html = replace_once(html, old_surprise, new_surprise, "texto da surpresa")

old_reply = '''<section>
      <div class="section-head"><div><div class="section-kicker">  agora é sua vez</div><h2>Quero ler o que você diria. TIRE PRINT, NÃO TEM BANCO DE DADOS</h2></div><div class="section-aside">Uma resposta, uma brincadeira, um elogio ou até uma reclamação sobre eu ter colocado basquete na página.</div></div>
      <div class="reply">
        <div style="min-width:0"><label for="reply-text">Uma cartinha de volta</label><textarea id="reply-text" placeholder="Escreva aqui, minha flor..."></textarea><p class="reply-note">O texto aparece apenas nesta página enquanto ela estiver aberta. Ele não é enviado nem salvo em nenhum serviço.</p></div>
        <button type="button" id="show-reply">Mostrar resposta</button>
        <div class="reply-output" id="reply-output" aria-live="polite"></div>
      </div>
    </section>'''
new_reply = '''<section>
      <div class="section-head">
        <div><div class="section-kicker">agora é sua vez</div><h2>Uma cartinha de volta.</h2></div>
        <div class="section-aside">Uma resposta, uma brincadeira, um elogio ou até uma reclamação sobre eu ter colocado basquete na página. Quero ler do seu jeitinho.</div>
      </div>
      <div class="reply">
        <div class="reply-field">
          <label for="reply-text">O que você gostaria de me dizer?</label>
          <textarea id="reply-text" placeholder="Escreva aqui, minha flor..." rows="4"></textarea>
          <p class="reply-note">Sua resposta fica somente nesta página, enquanto ela estiver aberta. Nada é enviado nem guardado em um servidor. Você pode copiá-la ou tirar um print para guardar.</p>
        </div>
        <div class="reply-actions">
          <button type="button" id="show-reply">Revelar cartinha</button>
          <button type="button" id="copy-reply" class="secondary copy-reply" hidden>Copiar resposta</button>
        </div>
        <div class="reply-output" id="reply-output" aria-live="polite"></div>
      </div>
    </section>'''
html = replace_once(html, old_reply, new_reply, "seção da cartinha de volta")

old_footer = '''<footer class="footer"><span class="heartline">“Cristo em primeiro lugar; que Ele também seja o centro do nosso amor.”</span>FEITO COM CARINHO · PEDRO · PARA MY FALL<br>OITO MESES DE NÓS, OITO MESES DE CRISTO <span style="color:var(--pink)">♡</span></footer>'''
new_footer = '''<footer class="footer">
      <span class="footer-symbol" aria-hidden="true">∞</span>
      <span class="heartline">“Cristo em primeiro lugar; que Ele também seja o centro do nosso amor.”</span>
      <p class="footer-message">Oito meses de nós. E ainda há tanto para viver, com Cristo no centro.</p>
      <span class="footer-credit">UM REGISTRO FEITO COM CARINHO · PEDRO ♡ MANU · PARA MINHA FLOR</span>
    </footer>'''
html = replace_once(html, old_footer, new_footer, "rodapé")

# JavaScript: notificações reutilizáveis, cópia da resposta, mídias ausentes e ritmo do jogo.
js = replace_once(
    js,
    "let toastTimer;\n    document.getElementById('heart-button').addEventListener('click', () => {",
    """let toastTimer;
    function notify(message) {
      const toast = document.getElementById('toast');
      toast.textContent = message;
      toast.classList.add('show');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toast.classList.remove('show'), 3600);
    }
    document.getElementById('heart-button').addEventListener('click', () => {""",
    "função de notificação",
)
js = replace_once(
    js,
    """      const toast = document.getElementById('toast');
      toast.textContent = sweetMessages[Math.floor(Math.random() * sweetMessages.length)];
      toast.classList.add('show');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toast.classList.remove('show'), 3600);""",
    "      notify(sweetMessages[Math.floor(Math.random() * sweetMessages.length)]);",
    "mensagem do coração",
)

old_reply_js = '''document.getElementById('show-reply').addEventListener('click', () => {
      const value = document.getElementById('reply-text').value.trim();
      const output = document.getElementById('reply-output');
      if (!value) {
        output.textContent = 'Escreva qualquer coisinha antes de mostrar sua resposta. 🩵';
      } else {
        output.textContent = 'Uma resposta da Manu: “' + value + '”';
      }
      output.classList.add('show');
    });'''
new_reply_js = '''document.getElementById('show-reply').addEventListener('click', () => {
      const value = document.getElementById('reply-text').value.trim();
      const output = document.getElementById('reply-output');
      const copyButton = document.getElementById('copy-reply');
      if (!value) {
        output.textContent = 'Escreva qualquer coisinha antes de revelar sua cartinha. 🩵';
        copyButton.hidden = true;
      } else {
        output.textContent = 'Uma cartinha da Manu:\\n\\n“' + value + '”';
        copyButton.hidden = false;
      }
      output.classList.add('show');
    });

    document.getElementById('copy-reply').addEventListener('click', async () => {
      const value = document.getElementById('reply-text').value.trim();
      if (!value) return;
      const textToCopy = 'Uma cartinha da Manu:\\n\\n“' + value + '”';
      try {
        await navigator.clipboard.writeText(textToCopy);
        notify('Cartinha copiada. Guarde com carinho. 🩵');
      } catch (error) {
        notify('Não foi possível copiar automaticamente. Você ainda pode selecionar o texto e tirar um print. 🩵');
      }
    });'''
js = replace_once(js, old_reply_js, new_reply_js, "lógica da cartinha e botão copiar")
if "setTimeout(moveHoop, 190)" not in js:
    raise RuntimeError("Não encontrei o intervalo original do jogo de basquete.")
js = js.replace("setTimeout(moveHoop, 190)", "setTimeout(moveHoop, 900)")
js = replace_once(js, "    }, 1250);", "    }, 2200);", "frequência das pétalas")

old_gallery_js = '''    // Galeria: ampliar e fechar fotografias.
    const photoViewer = document.getElementById('photo-viewer');
    const viewerImage = document.getElementById('viewer-image');
    document.querySelectorAll('.memory-photo').forEach((photo) => {
      photo.addEventListener('click', () => {
        viewerImage.src = photo.dataset.photo;
        photoViewer.classList.add('open');
        document.body.style.overflow = 'hidden';
      });
    });
    function closePhotoViewer() {
      photoViewer.classList.remove('open');
      document.body.style.overflow = '';
      viewerImage.removeAttribute('src');
    }
    document.getElementById('close-photo').addEventListener('click', closePhotoViewer);
    photoViewer.addEventListener('click', (event) => {
      if (event.target === photoViewer) closePhotoViewer();
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape') closePhotoViewer();
    });'''
new_gallery_js = '''    // Galeria: amplia fotografias e preserva um estado elegante quando um arquivo falta.
    const photoViewer = document.getElementById('photo-viewer');
    const viewerImage = document.getElementById('viewer-image');
    let lastPhotoTrigger = null;
    document.querySelectorAll('.memory-photo').forEach((photo) => {
      const image = photo.querySelector('img');

      function markPhotoUnavailable() {
        if (photo.dataset.unavailable === 'true') return;
        photo.dataset.unavailable = 'true';
        photo.classList.add('photo-unavailable');
        const fallback = document.createElement('span');
        fallback.className = 'photo-fallback';
        fallback.textContent = 'FOTOGRAFIA AINDA NÃO DISPONÍVEL';
        fallback.setAttribute('aria-hidden', 'true');
        photo.insertBefore(fallback, photo.firstChild);
      }

      if (image) image.addEventListener('error', markPhotoUnavailable, { once: true });

      photo.addEventListener('click', () => {
        if (!image || photo.dataset.unavailable === 'true' || !image.complete || image.naturalWidth === 0) {
          markPhotoUnavailable();
          notify('Esta lembrança ainda não tem uma fotografia publicada aqui. 🩵');
          return;
        }
        lastPhotoTrigger = photo;
        viewerImage.src = image.currentSrc || photo.dataset.photo;
        photoViewer.classList.add('open');
        document.body.style.overflow = 'hidden';
        document.getElementById('close-photo').focus();
      });
    });

    function closePhotoViewer() {
      photoViewer.classList.remove('open');
      document.body.style.overflow = '';
      viewerImage.removeAttribute('src');
      if (lastPhotoTrigger) lastPhotoTrigger.focus();
    }
    document.getElementById('close-photo').addEventListener('click', closePhotoViewer);
    photoViewer.addEventListener('click', (event) => {
      if (event.target === photoViewer) closePhotoViewer();
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && photoViewer.classList.contains('open')) closePhotoViewer();
    });

    // O vídeo apresenta uma alternativa visual caso o arquivo ainda não exista.
    const memoryVideo = document.getElementById('memory-video');
    const videoFallback = document.getElementById('video-fallback');
    if (memoryVideo && videoFallback) {
      memoryVideo.addEventListener('error', () => {
        memoryVideo.hidden = true;
        videoFallback.hidden = false;
      });
      memoryVideo.addEventListener('canplay', () => {
        memoryVideo.hidden = false;
        videoFallback.hidden = true;
      });
    }'''
js = replace_once(js, old_gallery_js, new_gallery_js, "tratamento de erros da galeria e do vídeo")

# CSS: estados vazios, vídeo, cartinha e fechamento editorial.
css_add = '''

/* Refinamentos da edição: estados vazios, vídeo, resposta e encerramento. */
.memory-photo.photo-unavailable {
  cursor: default;
  background:
    radial-gradient(ellipse at 50% 35%, rgba(169,239,255,.12), transparent 55%),
    radial-gradient(ellipse at 85% 85%, rgba(255,199,226,.10), transparent 45%),
    #111321;
}
.memory-photo.photo-unavailable:hover {
  transform: none;
  border-color: rgba(169,239,255,.28);
  box-shadow: none;
}
.memory-photo.photo-unavailable .photo-fallback {
  position: absolute;
  inset: 0;
  z-index: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
  color: rgba(231,235,249,.58);
  font: 9px/1.6 var(--mono);
  letter-spacing: .16em;
  text-align: center;
}
.memory-photo.photo-unavailable .photo-fallback::before {
  content: "♡";
  display: block;
  position: absolute;
  top: 34%;
  left: 50%;
  transform: translate(-50%,-50%);
  color: rgba(255,199,226,.68);
  font: 2.3rem var(--serif);
}
.memory-photo.photo-unavailable img { display: none; }
.memory-photo.photo-unavailable .memory-caption { z-index: 2; }

.memory-video-section { margin-top: 26px; }
.memory-video { padding: clamp(12px, 2vw, 18px); }
.video-frame {
  position: relative;
  overflow: hidden;
  border: 1px solid rgba(255,255,255,.1);
  border-radius: 15px;
  background:
    radial-gradient(ellipse at 20% 20%, rgba(169,239,255,.12), transparent 45%),
    radial-gradient(ellipse at 85% 80%, rgba(255,199,226,.12), transparent 46%),
    #080910;
}
.memory-video video { position: relative; z-index: 1; }
.video-fallback {
  min-height: clamp(220px, 40vw, 440px);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 12px;
  padding: clamp(24px, 6vw, 60px);
  text-align: center;
}
.video-fallback[hidden] { display: none !important; }
.video-fallback-mark { color: var(--pink); font: 1.2rem var(--serif); }
.video-fallback strong {
  max-width: 520px;
  color: var(--white);
  font: 500 clamp(1.25rem, 3vw, 2rem)/1.25 var(--serif);
}
.video-fallback p {
  max-width: 450px;
  margin: 0;
  color: var(--muted);
  font-size: .84rem;
  line-height: 1.7;
}
.video-caption { max-width: 760px; }

.reply { grid-template-columns: minmax(0,1fr); }
.reply-field { min-width: 0; }
.reply textarea { min-height: 125px; }
.reply-actions {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
}
.reply-output {
  padding: 22px 24px;
  border: 1px solid rgba(169,239,255,.18);
  border-left: 2px solid var(--pink);
  border-radius: 14px;
  background: linear-gradient(135deg, rgba(169,239,255,.07), rgba(255,199,226,.045));
  font: italic 1.05rem/1.8 var(--serif);
}
.reply-output[hidden], .copy-reply[hidden] { display: none !important; }
.copy-reply { margin: 0; }

.footer {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  margin-top: 44px;
  padding: 35px 14px 10px;
  letter-spacing: .12em;
}
.footer-symbol { color: var(--pink); font: 2rem var(--serif); line-height: 1; }
.footer .heartline {
  max-width: 640px;
  margin: 0;
  line-height: 1.55;
  text-wrap: balance;
}
.footer-message {
  margin: 0;
  color: #b9bbca;
  font: italic .95rem/1.7 var(--serif);
  letter-spacing: .02em;
}
.footer-credit {
  margin-top: 8px;
  color: #85889b;
  font: 9px/1.8 var(--mono);
  letter-spacing: .14em;
  text-align: center;
}
@media (max-width: 560px) {
  .memory-photo.photo-unavailable .photo-fallback { padding: 14px; font-size: 7px; }
  .reply-actions { align-items: stretch; flex-direction: column; }
  .reply-actions button { width: 100%; }
  .footer .heartline { font-size: 1.12rem; }
}
@media (prefers-reduced-motion: reduce) {
  .memory-photo.photo-unavailable,
  .memory-photo.photo-unavailable:hover { transition: none; }
}
'''
if "/* Refinamentos da edição: estados vazios" in css:
    raise SystemExit("O CSS de refinamento já parece estar aplicado. Nenhuma alteração foi feita.")
css += css_add

# Validate all content before touching the original files.
if html.count('class="memory-video-section"') != 1:
    raise RuntimeError("Validação falhou: seção de vídeo ausente ou duplicada.")
if html.count('id="copy-reply"') != 1:
    raise RuntimeError("Validação falhou: botão de cópia ausente ou duplicado.")
if "FOTOGRAFIA AINDA NÃO DISPONÍVEL" not in js or "videoFallback.hidden = false" not in js:
    raise RuntimeError("Validação falhou: tratamento de mídia ausente incompleto.")

stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
for path in FILES:
    backup = path.with_name(path.name + f".backup-{stamp}")
    shutil.copy2(path, backup)

(ROOT / "index.html").write_text(html, encoding="utf-8")
(ROOT / "script.js").write_text(js, encoding="utf-8")
(ROOT / "style.css").write_text(css, encoding="utf-8")

print("Melhorias aplicadas com sucesso.")
print("Backups originais criados ao lado dos três arquivos.")
print("Arquivos atualizados: index.html, script.js e style.css")
print("Observação: as fotografias e o vídeo originais precisam estar na pasta assets/ para aparecerem.")
