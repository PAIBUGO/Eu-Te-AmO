const sweetMessages = [
      'Minha flor, até quando você está quietinha, sua presença me faz bem. 🩵',
      'Lembrete: seus cachos são lindos. E eu prometo não bagunçar. ksksks',
      'Você, uma quadra, uma bola e uma competição que eu provavelmente vou perder. 🏀',
      'Ainda temos yakisoba para provar, livros para dividir e muitos céus para observar. 🌅',
      'Gosto de ouvir você falar. Não precisa encurtar suas histórias comigo. 💌',
      'Que Deus cuide de nós e nos ensine a amar com paciência, verdade e sabedoria. 🤍'
    ];
    let toastTimer;
    document.getElementById('heart-button').addEventListener('click', () => {
      const toast = document.getElementById('toast');
      toast.textContent = sweetMessages[Math.floor(Math.random() * sweetMessages.length)];
      toast.classList.add('show');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toast.classList.remove('show'), 3600);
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
      if (!value) {
        output.textContent = 'Escreva qualquer coisinha antes de mostrar sua resposta. 🩵';
      } else {
        output.textContent = 'Uma resposta da Manu: “' + value + '”';
      }
      output.classList.add('show');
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
          gameMessage.textContent = '🏆 OITO CESTAS! Eu sabia que você conseguiria. Agora pode comemorar, campeã.';
          document.getElementById('start-game').textContent = 'Jogar novamente';
          burstPetals(18);
        } else {
          gameMessage.textContent = ['Boa! Mais uma. 🏀', 'Essa foi bonita!', 'Aí sim, minha atleta!', 'Não dá chance para a concorrência!'][Math.floor(Math.random() * 4)];
          hoopTimer = setTimeout(moveHoop, 180);
        }
      });
      court.appendChild(ball);
      hoopTimer = setTimeout(moveHoop, 1900);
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
    }, 1250);

    // Galeria: ampliar e fechar fotografias.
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
    });
