// Voice Mode Handler for E-audit
// Utilise l'API Web Speech pour la reconnaissance vocale

class VoiceMode {
    constructor() {
        this.isRecording = false;
        this.recognition = null;
        this.synthesis = window.speechSynthesis;
        this.homeVoiceBtn = document.getElementById('homeVoiceBtn');
        this.chatVoiceBtn = document.getElementById('chatVoiceBtn');

        this.initSpeechRecognition();
        this.setupEventListeners();
    }

    initSpeechRecognition() {
        // Vérifier la compatibilité du navigateur
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

        if (!SpeechRecognition) {
            console.warn('[Voice] Speech Recognition not supported');
            this.disableVoiceButtons();
            return;
        }

        this.recognition = new SpeechRecognition();
        this.recognition.continuous = false;
        this.recognition.interimResults = false;
        this.recognition.lang = 'fr-FR'; // Français par défaut

        // Événements de reconnaissance vocale
        this.recognition.onstart = () => {
            console.log('[Voice] Recording started');
            this.isRecording = true;
            this.updateButtonState(true);
        };

        this.recognition.onend = () => {
            console.log('[Voice] Recording ended');
            this.isRecording = false;
            this.updateButtonState(false);
        };

        this.recognition.onresult = (event) => {
            const transcript = event.results[0][0].transcript;
            console.log('[Voice] Transcript:', transcript);
            this.handleTranscript(transcript);
        };

        this.recognition.onerror = (event) => {
            console.error('[Voice] Error:', event.error);
            this.isRecording = false;
            this.updateButtonState(false);

            if (event.error === 'no-speech') {
                this.showNotification('Aucune parole détectée');
            } else if (event.error === 'not-allowed') {
                this.showNotification('Microphone non autorisé');
            }
        };
    }

    setupEventListeners() {
        if (this.homeVoiceBtn) {
            this.homeVoiceBtn.addEventListener('click', () => this.toggleRecording());
        }

        if (this.chatVoiceBtn) {
            this.chatVoiceBtn.addEventListener('click', () => this.toggleRecording());
        }
    }

    toggleRecording() {
        if (!this.recognition) {
            this.showNotification('Reconnaissance vocale non disponible');
            return;
        }

        if (this.isRecording) {
            this.stopRecording();
        } else {
            this.startRecording();
        }
    }

    startRecording() {
        try {
            this.recognition.start();
        } catch (error) {
            console.error('[Voice] Start error:', error);
            this.showNotification('Erreur de démarrage du microphone');
        }
    }

    stopRecording() {
        if (this.recognition) {
            this.recognition.stop();
        }
    }

    updateButtonState(recording) {
        const buttons = [this.homeVoiceBtn, this.chatVoiceBtn];

        buttons.forEach(btn => {
            if (btn) {
                if (recording) {
                    btn.classList.add('recording');
                    btn.title = 'Arrêter l\'enregistrement';
                } else {
                    btn.classList.remove('recording');
                    btn.title = 'Mode vocal';
                }
            }
        });
    }

    handleTranscript(transcript) {
        // Insérer le texte transcrit dans le champ de saisie actif
        const homeInput = document.getElementById('homeInput');
        const chatInput = document.getElementById('messageInput');

        if (homeInput && !homeInput.closest('.home-view').classList.contains('hidden')) {
            homeInput.value = transcript;
            homeInput.focus();
            // Déclencher l'événement input pour activer le bouton d'envoi
            homeInput.dispatchEvent(new Event('input', { bubbles: true }));
        } else if (chatInput) {
            chatInput.value = transcript;
            chatInput.focus();
            chatInput.dispatchEvent(new Event('input', { bubbles: true }));
        }
    }

    speak(text) {
        if (!this.synthesis) {
            console.warn('[Voice] Speech Synthesis not supported');
            return;
        }

        // Arrêter toute synthèse en cours
        this.synthesis.cancel();

        const utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = 'fr-FR';
        utterance.rate = 1.0;
        utterance.pitch = 1.0;
        utterance.volume = 1.0;

        utterance.onstart = () => {
            console.log('[Voice] Speaking started');
        };

        utterance.onend = () => {
            console.log('[Voice] Speaking ended');
        };

        utterance.onerror = (event) => {
            console.error('[Voice] Speech error:', event.error);
        };

        this.synthesis.speak(utterance);
    }

    stopSpeaking() {
        if (this.synthesis) {
            this.synthesis.cancel();
        }
    }

    disableVoiceButtons() {
        const buttons = [this.homeVoiceBtn, this.chatVoiceBtn];
        buttons.forEach(btn => {
            if (btn) {
                btn.disabled = true;
                btn.style.opacity = '0.5';
                btn.style.cursor = 'not-allowed';
                btn.title = 'Reconnaissance vocale non disponible';
            }
        });
    }

    showNotification(message) {
        // Afficher une notification temporaire
        console.log('[Voice] Notification:', message);
        // TODO: Implémenter une notification visuelle dans l'UI
    }

    // Changer la langue de reconnaissance
    setLanguage(lang) {
        if (this.recognition) {
            this.recognition.lang = lang;
            console.log('[Voice] Language set to:', lang);
        }
    }
}

// Initialiser le mode vocal au chargement de la page
let voiceMode;
document.addEventListener('DOMContentLoaded', () => {
    voiceMode = new VoiceMode();
    console.log('[Voice] Voice mode initialized');
});

// Exporter pour utilisation dans d'autres scripts
window.voiceMode = voiceMode;
