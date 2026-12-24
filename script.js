const sweetMessages = [
  'Minha flor, até quando você está quietinha, sua presença me faz bem. 🩵',
  'Lembrete: seus cachos são lindos. E eu prometo não bagunçar. ksksks',
  'Você, uma quadra, uma bola e uma competição que eu provavelmente vou perder. 🏀',
  'Ainda temos muitas comidas para provar, livros para dividir e muitos céus para observar. 🌅',
  'Gosto de ouvir você falar. Não precisa encurtar suas histórias comigo. 💌',
  'Que Deus cuide de nós e nos ensine a amar com paciência, verdade e sabedoria. 🤍',

    'Minha flor, espero que hoje você encontre motivos para sorrir até nas pequenas coisas. 🌷',

'Seus olhos têm esse jeito de me lembrar o outono: bonitos, tranquilos e cheios de encanto. 🍂',

'Um dia ainda teremos aquela estante enorme, cheia de livros e histórias para compartilhar. 📚',

'Não importa quantas vezes você me desafie no basquete, eu ainda vou querer outra partida. 🏀',

'Espero que nunca faltem flores no seu caminho, nem motivos para lembrar o quanto você é especial. 🌸',

'Você tem um jeitinho tão seu de enxergar as coisas. Gosto de conhecer o mundo um pouquinho pelos seus olhos. 🩵',

'Que um dia possamos olhar para trás e sorrir por todas as pequenas aventuras que vivemos.',

'Já estou considerando criar uma planilha para registrar nossas futuras avaliações gastronômicas. ksksks 🍜',

'Entre uma conversa sobre matemática, um livro e uma partida de basquete, sempre encontro mais um motivo para admirar você.',

'Minha futura companhia de passeios, livrarias, praias e observações aleatórias do céu. 🌅',

'Não se esqueça de descansar, minha flor. Você também merece dias sem cobranças. 🤍',

'Admiro sua dedicação, inclusive quando você mesma não percebe o quanto está se esforçando.',

'Um dia quero conhecer todos esses lugares com você, sem pressa, aproveitando cada detalhe.',

'Você sabia que ainda temos muitas mangas para dividir? Essa parceria gastronômica precisa continuar. 🥭',

'Espero que seus sonhos floresçam no tempo certo e que Deus conduza cada um dos seus passos. 🌷',

'Se Sherlock precisasse investigar por que gosto tanto de você, acho que encontraria evidências demais. ksksks 🔎',

'Prometo continuar aprendendo sobre você, inclusive aquelas pequenas particularidades que ainda não conheço. 💌',

'Que nunca nos faltem conversas sinceras, respeito, companheirismo e vontade de fazer o bem um ao outro.',

'Minha atleta favorita merece uma medalha. Embora eu ainda questione algumas das suas decisões na quadra. ksksks 🏀',

'Tem dias em que não precisamos de grandes acontecimentos. Sua companhia já torna o dia especial. 🩵',

'Que Deus nos dê sabedoria para viver o presente com gratidão e construir o futuro com responsabilidade. 🤍',

'Um café, uma livraria, uma caminhada e você falando sobre algum livro. Parece um ótimo dia para mim.',

'Nunca deixe de lado essa sua curiosidade de conhecer, aprender e descobrir coisas novas.',

'Você é uma pessoa inteira, com seus próprios sonhos, planos e caminhos. E eu gosto de conhecer cada vez mais essa pessoa.',

'Minha flor, que seu coração encontre descanso na presença do Senhor hoje e sempre. 🕊️',

'Entre Orgulho e Preconceito e Sherlock, ainda precisamos descobrir qual personagem combina mais com você. ksksks 📖',

'Não esqueça: você não precisa conquistar o mundo todos os dias. Um passo de cada vez também é progresso.',

'Que nossas lembranças sejam construídas com verdade, carinho e Cristo sempre no centro. ❤️',

'Se eu pudesse escolher uma próxima aventura, seria descobrir mais um lugar bonito ao seu lado. 🌅',

'Um lembrete aleatório: gosto de você nos dias animados, nos tranquilos e em todos os seus jeitinhos.'
    ];
    let toastTimer;
    function notify(message) {
      const toast = document.getElementById('toast');
      toast.textContent = message;
      toast.classList.add('show');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toast.classList.remove('show'), 3600);
    }
    document.getElementById('heart-button').addEventListener('click', () => {
      notify(sweetMessages[Math.floor(Math.random() * sweetMessages.length)]);
      burstPetals(7);
    });

    document.getElementById('reveal-button').addEventListener('click', () => {
      const box = document.getElementById('reveal-box');
      box.classList.toggle('show');
      document.getElementById('reveal-button').textContent = box.classList.contains('show') ? 'Guardar essa surpresa ♡' : 'Descobrir a surpresa';
      if (box.classList.contains('show')) burstPetals(13);
    });

    document.getElementById('show-reply').addEventListener('click', () => {
      const value = document.getElementById('reply-text').value.trim();
      const output = document.getElementById('reply-output');
      const copyButton = document.getElementById('copy-reply');
      if (!value) {
        output.textContent = 'Escreva qualquer coisinha antes de revelar sua cartinha. 🩵';
        copyButton.hidden = true;
      } else {
        output.textContent = 'Uma cartinha da Manu:\n\n“' + value + '”';
        copyButton.hidden = false;
      }
      output.classList.add('show');
    });

    document.getElementById('copy-reply').addEventListener('click', async () => {
      const value = document.getElementById('reply-text').value.trim();
      if (!value) return;
      const textToCopy = 'Uma cartinha da Manu:\n\n“' + value + '”';
      try {
        await navigator.clipboard.writeText(textToCopy);
        notify('Cartinha copiada. Guarde com carinho. 🩵');
      } catch (error) {
        notify('Não foi possível copiar automaticamente. Você ainda pode selecionar o texto e tirar um print. 🩵');
      }
    });

    function burstPetals(amount) {
      const symbols = ['🌸', '🩵', '♡', '🍂'];
      for (let i = 0; i < amount; i++) {
        const el = document.createElement('span');
        el.className = 'petal';
        el.textContent = symbols[Math.floor(Math.random() * symbols.length)];
        el.style.left = Math.random() * 100 + 'vw';
        el.style.fontSize = (12 + Math.random() * 13) + 'px';
        el.style.animationDuration = (3.5 + Math.random() * 3) + 's';
        el.style.animationDelay = (Math.random() * .8) + 's';
        document.body.appendChild(el);
        setTimeout(() => el.remove(), 7500);
      }
    }

    // Desafio simples: oito acertos, sem cronômetro ou envio de dados.
    const court = document.getElementById('court');
    const scoreEl = document.getElementById('score');
    const gameMessage = document.getElementById('game-message');
    const intro = document.getElementById('game-intro');
    let score = 0;
    let gameActive = false;
    let hoopTimer = null;
    function moveHoop() {
      const old = court.querySelector('.hoop');
      if (old) old.remove();
      if (!gameActive) return;
      const ball = document.createElement('button');
      ball.type = 'button';
      ball.className = 'hoop';
      ball.textContent = '🏀';
      ball.setAttribute('aria-label', 'Acertar cesta');
      ball.style.left = (7 + Math.random() * 82) + '%';
      ball.style.top = (9 + Math.random() * 69) + '%';
      ball.addEventListener('click', (event) => {
        event.stopPropagation();
        if (!gameActive) return;
        score++;
        scoreEl.textContent = score + '/8';
        ball.remove();
        if (score >= 8) {
          gameActive = false;
          clearTimeout(hoopTimer);
          gameMessage.textContent = '🏆 OITO CESTAS! Eu sabia que você conseguiria. Agora pode comemorar, minha campeã.';
          document.getElementById('start-game').textContent = 'Jogar novamente';
          burstPetals(18);
        } else {
          gameMessage.textContent = ['Boa! Mais uma. 🏀', 'Essa foi bonita!', 'Aí sim, minha atleta!', 'Não dá chance para a concorrência!'][Math.floor(Math.random() * 4)];
          hoopTimer = setTimeout(moveHoop, 900);
        }
      });
      court.appendChild(ball);
      hoopTimer = setTimeout(moveHoop, 900);
    }
    document.getElementById('start-game').addEventListener('click', () => {
      clearTimeout(hoopTimer);
      const existing = court.querySelector('.hoop');
      if (existing) existing.remove();
      score = 0;
      gameActive = true;
      scoreEl.textContent = '0/8';
      intro.style.display = 'none';
      gameMessage.textContent = 'Valendo! Acerte a bola. 🩵';
      document.getElementById('start-game').textContent = 'Recomeçar desafio';
      moveHoop();
    });

    // Pequenos detalhes de atmosfera, sem carregar imagens externas.
    setInterval(() => {
      if (document.hidden) return;
      const el = document.createElement('span');
      el.className = 'petal';
      el.textContent = Math.random() > .5 ? '🍂' : '🌸';
      el.style.left = Math.random() * 100 + 'vw';
      el.style.fontSize = (10 + Math.random() * 10) + 'px';
      el.style.opacity = '.48';
      el.style.animationDuration = (7 + Math.random() * 5) + 's';
      document.body.appendChild(el);
      setTimeout(() => el.remove(), 13000);
    }, 2200);

    // Galeria: amplia fotografias e preserva um estado elegante quando um arquivo falta.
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
    }
