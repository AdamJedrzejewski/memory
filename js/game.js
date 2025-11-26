// ===== RETRO MEMORY - GAME LOGIC =====

// Game State
let gameState = {
    currentCategory: null,
    cards: [],
    flippedCards: [],
    matchedPairs: 0,
    moves: 0,
    timer: 0,
    timerInterval: null,
    canFlip: true,
    vocabulary: null
};

// Load vocabulary data
async function loadVocabulary() {
    try {
        const response = await fetch('data/vocabulary.json');
        gameState.vocabulary = await response.json();
        console.log('Vocabulary loaded:', gameState.vocabulary);
    } catch (error) {
        console.error('Error loading vocabulary:', error);
        // Fallback vocabulary
        gameState.vocabulary = {
            food: [
                { en: "apple", pl: "jabłko", icon: "apple.png" },
                { en: "bread", pl: "chleb", icon: "bread.png" },
                { en: "cheese", pl: "ser", icon: "cheese.png" },
                { en: "milk", pl: "mleko", icon: "milk.png" },
                { en: "carrot", pl: "marchewka", icon: "carrot.png" },
                { en: "banana", pl: "banan", icon: "banana.png" },
                { en: "fish", pl: "ryba", icon: "fish.png" },
                { en: "cake", pl: "ciasto", icon: "cake.png" }
            ]
        };
    }
}

// Initialize game on page load
window.addEventListener('DOMContentLoaded', () => {
    loadVocabulary();
    setupKeyboardControls();
});

// Keyboard Controls
function setupKeyboardControls() {
    document.addEventListener('keydown', (e) => {
        const winScreen = document.getElementById('win-screen');
        if (e.code === 'Space' && winScreen.classList.contains('active')) {
            showCategorySelect();
        }
    });
}

// Screen Navigation
function showScreen(screenId) {
    document.querySelectorAll('.screen').forEach(screen => {
        screen.classList.remove('active');
    });
    document.getElementById(screenId).classList.add('active');
    playSound('menu');
}

function showStartScreen() {
    showScreen('start-screen');
}

function showInstructions() {
    showScreen('instructions-screen');
}

function showCategorySelect() {
    showScreen('category-screen');
}

function quitGame() {
    stopTimer();
    showStartScreen();
}

// Game Initialization
function startGame(category) {
    gameState.currentCategory = category;
    resetGameState();
    generateCards();
    renderBoard();
    startTimer();
    showScreen('game-screen');
    playSound('start');
}

function resetGameState() {
    gameState.cards = [];
    gameState.flippedCards = [];
    gameState.matchedPairs = 0;
    gameState.moves = 0;
    gameState.timer = 0;
    gameState.canFlip = true;
    stopTimer();
    updateStats();
}

function resetGame() {
    playSound('menu');
    startGame(gameState.currentCategory);
}

// Card Generation
function generateCards() {
    const words = gameState.vocabulary[gameState.currentCategory];
    gameState.cards = [];

    words.forEach((word, index) => {
        // Text card
        gameState.cards.push({
            id: `text-${index}`,
            type: 'text',
            value: word.en,
            pairId: index,
            icon: word.icon
        });

        // Image card
        gameState.cards.push({
            id: `image-${index}`,
            type: 'image',
            value: word.icon,
            pairId: index,
            text: word.en
        });
    });

    // Shuffle cards using Fisher-Yates algorithm
    shuffleArray(gameState.cards);
}

function shuffleArray(array) {
    for (let i = array.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [array[i], array[j]] = [array[j], array[i]];
    }
}

// Board Rendering
function renderBoard() {
    const board = document.getElementById('game-board');
    board.innerHTML = '';

    gameState.cards.forEach((card, index) => {
        const cardElement = createCardElement(card, index);
        board.appendChild(cardElement);
    });
}

function createCardElement(card, index) {
    const cardDiv = document.createElement('div');
    cardDiv.className = 'card';
    cardDiv.dataset.index = index;
    cardDiv.dataset.pairId = card.pairId;

    const cardBack = document.createElement('div');
    cardBack.className = 'card-face card-back';

    const cardFront = document.createElement('div');
    cardFront.className = 'card-face card-front';

    if (card.type === 'text') {
        const textElement = document.createElement('div');
        textElement.className = 'card-text';
        textElement.textContent = card.value;
        cardFront.appendChild(textElement);
    } else {
        const imgElement = document.createElement('img');
        imgElement.className = 'card-image';
        imgElement.src = `assets/images/${card.value}`;
        imgElement.alt = card.text;
        cardFront.appendChild(imgElement);
    }

    cardDiv.appendChild(cardBack);
    cardDiv.appendChild(cardFront);

    cardDiv.addEventListener('click', () => handleCardClick(index));

    return cardDiv;
}

// Card Click Handler
function handleCardClick(index) {
    if (!gameState.canFlip) return;

    const cardElement = document.querySelector(`[data-index="${index}"]`);

    // Prevent clicking already flipped or matched cards
    if (cardElement.classList.contains('flipped') ||
        cardElement.classList.contains('matched')) {
        return;
    }

    // Flip the card
    flipCard(cardElement, index);
    playSound('flip');

    gameState.flippedCards.push({ element: cardElement, index: index });

    // Check for match when two cards are flipped
    if (gameState.flippedCards.length === 2) {
        gameState.moves++;
        updateStats();
        checkForMatch();
    }
}

function flipCard(cardElement, index) {
    cardElement.classList.add('flipped');
}

function checkForMatch() {
    gameState.canFlip = false;

    const [card1, card2] = gameState.flippedCards;
    const pairId1 = card1.element.dataset.pairId;
    const pairId2 = card2.element.dataset.pairId;

    if (pairId1 === pairId2) {
        // Match found!
        setTimeout(() => {
            card1.element.classList.add('matched');
            card2.element.classList.add('matched');
            gameState.matchedPairs++;
            updateStats();
            gameState.flippedCards = [];
            gameState.canFlip = true;
            playSound('match');

            // Check if game is won
            if (gameState.matchedPairs === 8) {
                setTimeout(() => {
                    winGame();
                }, 500);
            }
        }, 500);
    } else {
        // No match - flip back
        setTimeout(() => {
            card1.element.classList.remove('flipped');
            card2.element.classList.remove('flipped');
            gameState.flippedCards = [];
            gameState.canFlip = true;
            playSound('wrong');
        }, 1000);
    }
}

// Timer
function startTimer() {
    stopTimer();
    gameState.timerInterval = setInterval(() => {
        gameState.timer++;
        updateStats();
    }, 1000);
}

function stopTimer() {
    if (gameState.timerInterval) {
        clearInterval(gameState.timerInterval);
        gameState.timerInterval = null;
    }
}

function formatTime(seconds) {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
}

// Stats Update
function updateStats() {
    document.getElementById('timer').textContent = formatTime(gameState.timer);
    document.getElementById('pairs').textContent = `${gameState.matchedPairs}/8`;
    document.getElementById('moves').textContent = gameState.moves;
}

// Win Game
function winGame() {
    stopTimer();
    playSound('win');

    document.getElementById('final-time').textContent = formatTime(gameState.timer);
    document.getElementById('final-moves').textContent = gameState.moves;

    showScreen('win-screen');
}

// Sound Effects (Basic implementation)
function playSound(type) {
    // Create simple beep sounds using Web Audio API
    const audioContext = new (window.AudioContext || window.webkitAudioContext)();
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();

    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);

    let frequency = 440;
    let duration = 0.1;

    switch(type) {
        case 'flip':
            frequency = 523; // C5
            duration = 0.1;
            break;
        case 'match':
            frequency = 659; // E5
            duration = 0.2;
            // Play a chord
            setTimeout(() => {
                playTone(784, 0.2); // G5
            }, 50);
            break;
        case 'wrong':
            frequency = 220; // A3
            duration = 0.3;
            break;
        case 'win':
            // Victory melody
            playTone(523, 0.15); // C5
            setTimeout(() => playTone(659, 0.15), 150); // E5
            setTimeout(() => playTone(784, 0.15), 300); // G5
            setTimeout(() => playTone(1047, 0.4), 450); // C6
            return;
        case 'start':
            frequency = 392; // G4
            duration = 0.15;
            break;
        case 'menu':
            frequency = 523; // C5
            duration = 0.05;
            break;
    }

    playTone(frequency, duration);
}

function playTone(frequency, duration) {
    const audioContext = new (window.AudioContext || window.webkitAudioContext)();
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();

    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);

    oscillator.frequency.value = frequency;
    oscillator.type = 'square'; // 8-bit style square wave

    gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
    gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + duration);

    oscillator.start(audioContext.currentTime);
    oscillator.stop(audioContext.currentTime + duration);
}
