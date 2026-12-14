// DATA STRUCTURE
// Deck: { id, name }
// Card: { id, deckId, question, answer }

let decks = [
  { id: "deck-1", name: "Git terms" },
  { id: "deck-2", name: "English words" }
];

let cards = [
  {
    id: "card-1",
    deckId: "deck-1",
    question: "What does git branch do?",
    answer: "Creates or lists branches in a repository."
  },
  {
    id: "card-2",
    deckId: "deck-1",
    question: "What does git pull do?",
    answer: "Fetches and merges changes from a remote repository."
  }
];

let activeDeckId = decks.length > 0 ? decks[0].id : null;
let editingCardId = null;

// DOM ELEMENTS
const deckNameInput = document.getElementById("deckNameInput");
const addDeckBtn = document.getElementById("addDeckBtn");
const deckList = document.getElementById("deckList");
const deckAlert = document.getElementById("deckAlert");

const activeDeckTitle = document.getElementById("activeDeckTitle");
const cardAlert = document.getElementById("cardAlert");
const cardForm = document.getElementById("cardForm");
const questionInput = document.getElementById("questionInput");
const answerInput = document.getElementById("answerInput");
const saveCardBtn = document.getElementById("saveCardBtn");
const cancelEditBtn = document.getElementById("cancelEditBtn");
const cardList = document.getElementById("cardList");

// VALIDATION HELPERS
function showAlert(element, message) {
  element.textContent = message;
  element.classList.remove("hidden");
}

function hideAlert(element) {
  element.textContent = "";
  element.classList.add("hidden");
}

function resetCardForm() {
  editingCardId = null;
  questionInput.value = "";
  answerInput.value = "";
  saveCardBtn.textContent = "Add Card";
  cancelEditBtn.classList.add("hidden");
  hideAlert(cardAlert);
}

// DECK CRUD
function createDeck() {
  hideAlert(deckAlert);
  const name = deckNameInput.value.trim();

  if (!name) {
    showAlert(deckAlert, "Deck name cannot be empty.");
    return;
  }

  const newDeck = {
    id: "deck-" + Date.now(),
    name: name
  };

  decks.push(newDeck);
  activeDeckId = newDeck.id;
  deckNameInput.value = "";
  resetCardForm();
  renderAll();
}

function selectDeck(deckId) {
  activeDeckId = deckId;
  resetCardForm();
  renderAll();
}

function deleteDeck(deckId, event) {
  event.stopPropagation();
  decks = decks.filter(deck => deck.id !== deckId);
  cards = cards.filter(card => card.deckId !== deckId);

  if (activeDeckId === deckId) {
    activeDeckId = decks.length > 0 ? decks[0].id : null;
  }

  resetCardForm();
  renderAll();
}

// CARD CRUD
function handleCardSubmit(event) {
  event.preventDefault();
  hideAlert(cardAlert);

  if (!activeDeckId) {
    showAlert(cardAlert, "Please select or create a deck first.");
    return;
  }

  const question = questionInput.value.trim();
  const answer = answerInput.value.trim();

  if (!question || !answer) {
    showAlert(cardAlert, "Both question and answer are required.");
    return;
  }

  if (editingCardId) {
    cards = cards.map(card =>
      card.id === editingCardId
        ? { ...card, question: question, answer: answer }
        : card
    );
    resetCardForm();
  } else {
    const newCard = {
      id: "card-" + Date.now(),
      deckId: activeDeckId,
      question: question,
      answer: answer
    };
    cards.push(newCard);
    questionInput.value = "";
    answerInput.value = "";
  }

  renderCards();
}

function startEditCard(cardId) {
  const card = cards.find(c => c.id === cardId);
  if (!card) return;

  editingCardId = card.id;
  questionInput.value = card.question;
  answerInput.value = card.answer;
  saveCardBtn.textContent = "Save Changes";
  cancelEditBtn.classList.remove("hidden");
  hideAlert(cardAlert);
  questionInput.focus();
}

function deleteCard(cardId) {
  cards = cards.filter(card => card.id !== cardId);
  if (editingCardId === cardId) {
    resetCardForm();
  }
  renderCards();
}

// RENDER FUNCTIONS
function renderDecks() {
  deckList.innerHTML = "";

  if (decks.length === 0) {
    deckList.innerHTML = '<li class="empty-text">No decks available.</li>';
    return;
  }

  decks.forEach(deck => {
    const li = document.createElement("li");
    li.className = "deck-item" + (deck.id === activeDeckId ? " active" : "");
    li.onclick = () => selectDeck(deck.id);

    const span = document.createElement("span");
    span.textContent = deck.name;

    const delBtn = document.createElement("button");
    delBtn.type = "button";
    delBtn.className = "btn-delete";
    delBtn.textContent = "Delete";
    delBtn.onclick = (e) => deleteDeck(deck.id, e);

    li.appendChild(span);
    li.appendChild(delBtn);
    deckList.appendChild(li);
  });
}

function renderCards() {
  cardList.innerHTML = "";

  const activeDeck = decks.find(d => d.id === activeDeckId);
  if (!activeDeck) {
    activeDeckTitle.textContent = "Select or create a deck";
    cardList.innerHTML = '<li class="empty-text">No cards to display.</li>';
    return;
  }

  activeDeckTitle.textContent = `Deck: ${activeDeck.name}`;
  const deckCards = cards.filter(c => c.deckId === activeDeckId);

  if (deckCards.length === 0) {
    cardList.innerHTML = '<li class="empty-text">No cards in this deck yet.</li>';
    return;
  }

  deckCards.forEach(card => {
    const li = document.createElement("li");
    li.className = "card-item";

    const qEl = document.createElement("div");
    qEl.innerHTML = "<strong>Q:</strong> ";
    const qText = document.createElement("span");
    qText.textContent = card.question;
    qEl.appendChild(qText);

    const aEl = document.createElement("div");
    aEl.style.marginTop = "6px";
    aEl.innerHTML = "<strong>A:</strong> ";
    const aText = document.createElement("span");
    aText.textContent = card.answer;
    aEl.appendChild(aText);

    const actions = document.createElement("div");
    actions.className = "card-actions";

    const editBtn = document.createElement("button");
    editBtn.type = "button";
    editBtn.className = "btn-edit";
    editBtn.textContent = "Edit";
    editBtn.onclick = () => startEditCard(card.id);

    const deleteBtn = document.createElement("button");
    deleteBtn.type = "button";
    deleteBtn.className = "btn-delete";
    deleteBtn.textContent = "Delete";
    deleteBtn.onclick = () => deleteCard(card.id);

    actions.appendChild(editBtn);
    actions.appendChild(deleteBtn);

    li.appendChild(qEl);
    li.appendChild(aEl);
    li.appendChild(actions);
    cardList.appendChild(li);
  });
}

function renderAll() {
  renderDecks();
  renderCards();
}

// EVENT LISTENERS
addDeckBtn.addEventListener("click", createDeck);
deckNameInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") createDeck();
});
cardForm.addEventListener("submit", handleCardSubmit);
cancelEditBtn.addEventListener("click", resetCardForm);

// INITIAL RENDER
renderAll();