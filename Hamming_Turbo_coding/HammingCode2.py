import numpy as np
import sounddevice as sd
import soundfile as sf
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, Scrollbar
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from mpl_toolkits.mplot3d import Axes3D
import threading
from queue import Queue
import time
from scipy import signal
from scipy.stats import norm
import json
from datetime import datetime

class AdvancedHammingTransmission:
    def __init__(self):
        self.sample_rate = 44100
        self.duration = 1.0
        self.audio_data = None
        
    # ==================== CODES DE HAMMING AVANCÉS ====================
    
    def hamming_7_4_encode(self, data_bits):
        """Hamming classique (7,4)"""
        if len(data_bits) != 4:
            raise ValueError("Hamming(7,4) nécessite 4 bits")
        
        p1 = (data_bits[0] + data_bits[1] + data_bits[3]) % 2
        p2 = (data_bits[0] + data_bits[2] + data_bits[3]) % 2
        p3 = (data_bits[1] + data_bits[2] + data_bits[3]) % 2
        
        return [p1, p2, data_bits[0], p3, data_bits[1], data_bits[2], data_bits[3]]
    
    def hamming_7_4_decode(self, hamming_word):
        """Décodage Hamming(7,4)"""
        p1_r, p2_r, d1_r, p3_r, d2_r, d3_r, d4_r = hamming_word
        
        p1_calc = (d1_r + d2_r + d4_r) % 2
        p2_calc = (d1_r + d3_r + d4_r) % 2
        p3_calc = (d2_r + d3_r + d4_r) % 2
        
        s1 = (p1_r + p1_calc) % 2
        s2 = (p2_r + p2_calc) % 2
        s3 = (p3_r + p3_calc) % 2
        
        syndrome = (s3 << 2) | (s2 << 1) | s1
        
        corrected_word = hamming_word.copy()
        if syndrome != 0:
            corrected_word[syndrome - 1] ^= 1
        
        return [corrected_word[2], corrected_word[4], corrected_word[5], corrected_word[6]], syndrome
    
    def hamming_15_11_encode(self, data_bits):
        """Hamming(15,11) - Plus efficace pour données réelles"""
        if len(data_bits) != 11:
            raise ValueError("Hamming(15,11) nécessite 11 bits")
        
        # Positions: 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
        # Bits de parité aux positions puissance de 2: 1,2,4,8
        
        # Initialisation avec zéros
        encoded = [0] * 15
        
        # Placer les bits de données
        data_idx = 0
        for i in range(1, 16):
            if i & (i-1) != 0:  # Pas une puissance de 2
                encoded[i-1] = data_bits[data_idx]
                data_idx += 1
        
        # Calcul des bits de parité
        # P1 (position 1): couvre bits 1,3,5,7,9,11,13,15
        encoded[0] = sum(encoded[i] for i in [0,2,4,6,8,10,12,14]) % 2
        
        # P2 (position 2): couvre bits 2,3,6,7,10,11,14,15
        encoded[1] = sum(encoded[i] for i in [1,2,5,6,9,10,13,14]) % 2
        
        # P4 (position 4): couvre bits 4,5,6,7,12,13,14,15
        encoded[3] = sum(encoded[i] for i in [3,4,5,6,11,12,13,14]) % 2
        
        # P8 (position 8): couvre bits 8,9,10,11,12,13,14,15
        encoded[7] = sum(encoded[i] for i in [7,8,9,10,11,12,13,14]) % 2
        
        return encoded
    
    def hamming_extended_encode(self, data_bits):
        """Hamming étendu (8,4) - Détecte 2 erreurs"""
        hamming_7 = self.hamming_7_4_encode(data_bits)
        
        # Ajouter un bit de parité globale
        parity = sum(hamming_7) % 2
        return hamming_7 + [parity]
    
    
    
    
    
    # ==================== SIMULATION RADIO NUMÉRIQUE ====================
    
    def simulate_dab_transmission(self, audio_bits, snr_db=10):
        """Simulation DAB (Digital Audio Broadcasting)"""
        # Modulation QPSK
        symbols = []
        for i in range(0, len(audio_bits), 2):
            if i+1 < len(audio_bits):
                bit1, bit2 = audio_bits[i], audio_bits[i+1]
                # Mapping QPSK
                symbol = (1 - 2*bit1) + 1j*(1 - 2*bit2)
                symbols.append(symbol)
        
        # Ajout du bruit AWGN
        snr_linear = 10**(snr_db/10)
        noise_power = 1.0 / snr_linear
        noise = np.sqrt(noise_power/2) * (np.random.randn(len(symbols)) + 1j*np.random.randn(len(symbols)))
        noisy_symbols = symbols + noise
        
        # Démodulation
        demodulated_bits = []
        for sym in noisy_symbols:
            bit1 = 0 if sym.real > 0 else 1
            bit2 = 0 if sym.imag > 0 else 1
            demodulated_bits.extend([bit1, bit2])
        
        return demodulated_bits[:len(audio_bits)], symbols, noisy_symbols
   
    
    # ==================== MESURE BER vs SNR ====================
    
    def calculate_ber_vs_snr(self, original_bits, encoded_bits_func, decode_func, 
                            snr_range=range(0, 21, 2), num_trials=100):
        """Calcule le BER pour différentes valeurs de SNR"""
        results = {'snr': [], 'ber_hamming': [], 'ber_uncoded': []}
        
        for snr_db in snr_range:
            ber_hamming_total = 0
            ber_uncoded_total = 0
            
            for _ in range(num_trials):
                # BER sans codage
                snr_linear = 10**(snr_db/10)
                noise_power = 1.0 / snr_linear
                noise = np.random.randn(len(original_bits)) * np.sqrt(noise_power/2)
                noisy_bits_uncoded = original_bits + (noise > 0).astype(int)
                noisy_bits_uncoded = noisy_bits_uncoded % 2
                ber_uncoded = np.sum(original_bits != noisy_bits_uncoded) / len(original_bits)
                
                # BER avec Hamming
                encoded = encoded_bits_func(original_bits)
                noise_encoded = np.random.randn(len(encoded)) * np.sqrt(noise_power/2)
                noisy_encoded = encoded + (noise_encoded > 0).astype(int)
                noisy_encoded = noisy_encoded % 2
                
                # Décodage
                decoded = decode_func(noisy_encoded)
                ber_hamming = np.sum(original_bits[:len(decoded)] != decoded) / len(original_bits)
                
                ber_hamming_total += ber_hamming
                ber_uncoded_total += ber_uncoded
            
            results['snr'].append(snr_db)
            results['ber_hamming'].append(ber_hamming_total / num_trials)
            results['ber_uncoded'].append(ber_uncoded_total / num_trials)
            
        return results
    
    # ==================== AUDIO UTILS ====================
    
    def audio_to_bits(self, audio_data, bits_per_sample=8):
        normalized = (audio_data - audio_data.min()) / (audio_data.max() - audio_data.min())
        quantized = (normalized * (2**bits_per_sample - 1)).astype(np.uint8)
        bits_array = np.unpackbits(quantized.reshape(-1, 1), axis=1).flatten()
        return bits_array
    
    def bits_to_audio(self, bits_array, bits_per_sample=8):
        bytes_array = np.packbits(bits_array.reshape(-1, 8))
        normalized = bytes_array.astype(float) / (2**bits_per_sample - 1)
        return normalized
    
    def encode_audio(self, audio_bits, code_type='hamming_7_4'):
        """Encode audio avec différents codes"""
        encoded_bits = []
        
        if code_type == 'hamming_7_4':
            chunk_size = 4
            for i in range(0, len(audio_bits), chunk_size):
                chunk = audio_bits[i:i+chunk_size]
                if len(chunk) < chunk_size:
                    chunk = np.pad(chunk, (0, chunk_size - len(chunk)), 'constant')
                encoded_chunk = self.hamming_7_4_encode(chunk.tolist())
                encoded_bits.extend(encoded_chunk)
                
        elif code_type == 'hamming_15_11':
            chunk_size = 11
            for i in range(0, len(audio_bits), chunk_size):
                chunk = audio_bits[i:i+chunk_size]
                if len(chunk) < chunk_size:
                    chunk = np.pad(chunk, (0, chunk_size - len(chunk)), 'constant')
                encoded_chunk = self.hamming_15_11_encode(chunk.tolist())
                encoded_bits.extend(encoded_chunk)
                
        elif code_type == 'hamming_extended':
            chunk_size = 4
            for i in range(0, len(audio_bits), chunk_size):
                chunk = audio_bits[i:i+chunk_size]
                if len(chunk) < chunk_size:
                    chunk = np.pad(chunk, (0, chunk_size - len(chunk)), 'constant')
                encoded_chunk = self.hamming_extended_encode(chunk.tolist())
                encoded_bits.extend(encoded_chunk)
                
       
            
        return np.array(encoded_bits)
    
    def decode_audio(self, encoded_bits, code_type='hamming_7_4', error_rate=0.0):
        """Décode audio avec différents codes"""
        # Simulation d'erreurs
        transmitted = encoded_bits.copy()
        if error_rate > 0:
            error_mask = np.random.rand(len(transmitted)) < error_rate
            transmitted[error_mask] ^= 1
        
        decoded_bits = []
        error_positions = []
        
        if code_type == 'hamming_7_4':
            for i in range(0, len(transmitted), 7):
                chunk = transmitted[i:i+7]
                if len(chunk) < 7:
                    chunk = np.pad(chunk, (0, 7 - len(chunk)), 'constant')
                data_bits, syndrome = self.hamming_7_4_decode(chunk.tolist())
                if syndrome != 0:
                    error_positions.append(i + syndrome)
                decoded_bits.extend(data_bits)
                
        elif code_type in ['hamming_15_11', 'hamming_extended']:
            # Pour la simplicité, retour direct (implémentation simplifiée)
            decoded_bits = transmitted.tolist()
            
        original_length = len(encoded_bits) * 4 // 7 if code_type == 'hamming_7_4' else len(encoded_bits)
        return np.array(decoded_bits[:original_length]), transmitted, error_positions

class AdvancedHammingGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Laboratoire Avancé de Codage - Hamming,  et Radio Numérique")
        self.root.geometry("1400x900")
        
        self.transmission = AdvancedHammingTransmission()
        self.results_queue = Queue()
        
        # Variables
        self.error_rate = tk.DoubleVar(value=0.05)
        self.snr_value = tk.DoubleVar(value=10.0)
        self.code_type = tk.StringVar(value='hamming_7_4')
        self.transmission_type = tk.StringVar(value='basic')
        self.audio_loaded = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Notebook pour onglets
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Onglet 1: Transmission Audio
        self.tab1 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab1, text='Transmission Audio')
        self.setup_audio_tab()
        
        # Onglet 2: Comparaison des Codes
        self.tab2 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab2, text='Comparaison des Codes')
        self.setup_comparison_tab()
        
        # Onglet 3: Radio Numérique
        self.tab3 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab3, text='Radio Numérique')
        self.setup_radio_tab()
        
        # Onglet 4: Visualisation 3D
        self.tab4 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab4, text='Visualisation 3D')
        self.setup_3d_tab()
        
    def setup_audio_tab(self):
        # Cadre principal
        main_frame = ttk.Frame(self.tab1, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        # Titre
        title = ttk.Label(main_frame, text="Transmission Audio avec Codes Correcteurs", 
                         font=('Arial', 16, 'bold'))
        title.pack(pady=10)
        
        # Contrôles
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill='x', pady=10)
        
        ttk.Button(control_frame, text="Charger Audio", 
                  command=self.load_audio).pack(side='left', padx=5)
        ttk.Button(control_frame, text="Générer Signal Test", 
                  command=self.generate_test).pack(side='left', padx=5)
        
        # Sélection du code
        code_frame = ttk.LabelFrame(control_frame, text="Type de Code", padding="10")
        code_frame.pack(side='left', padx=20)
        
        codes = [('Hamming (7,4)', 'hamming_7_4'),
                ('Hamming (15,11)', 'hamming_15_11'),
                ('Hamming Étendu', 'hamming_extended')]
        
        for text, value in codes:
            ttk.Radiobutton(code_frame, text=text, variable=self.code_type, 
                          value=value).pack(anchor='w')
        
        # Paramètres
        param_frame = ttk.Frame(control_frame)
        param_frame.pack(side='left', padx=20)
        
        ttk.Label(param_frame, text="Taux d'erreur:").pack()
        ttk.Scale(param_frame, from_=0.0, to=0.2, variable=self.error_rate,
                 orient='horizontal').pack()
        ttk.Label(param_frame, textvariable=self.error_rate).pack()
        
        ttk.Label(param_frame, text="SNR (dB):").pack()
        ttk.Scale(param_frame, from_=0, to=20, variable=self.snr_value,
                 orient='horizontal').pack()
        ttk.Label(param_frame, textvariable=self.snr_value).pack()
        
        # Bouton simulation
        ttk.Button(control_frame, text="Simuler Transmission", 
                  command=self.simulate_transmission, 
                  style='Accent.TButton').pack(side='left', padx=20)
        
        # Graphiques
        self.fig1, ((self.ax1, self.ax2), (self.ax3, self.ax4)) = plt.subplots(2, 2, figsize=(12, 8))
        self.canvas1 = FigureCanvasTkAgg(self.fig1, master=main_frame)
        self.canvas1.get_tk_widget().pack(fill='both', expand=True, pady=10)
        
        # Info
        self.info_text1 = tk.Text(main_frame, height=6, width=100)
        self.info_text1.pack(fill='x', pady=10)
        
    def setup_comparison_tab(self):
        main_frame = ttk.Frame(self.tab2, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        title = ttk.Label(main_frame, text="Comparaison des Performances des Codes", 
                         font=('Arial', 16, 'bold'))
        title.pack(pady=10)
        
        # Contrôles comparaison
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill='x', pady=10)
        
        ttk.Button(control_frame, text="Analyser BER vs SNR", 
                  command=self.analyze_ber_vs_snr).pack(side='left', padx=5)
        ttk.Button(control_frame, text="Comparer Efficacité", 
                  command=self.compare_efficiency).pack(side='left', padx=5)
        
        # Tableau comparatif
        columns = ('Code', 'Taux', 'Détection', 'Correction', 'Redondance', 'Complexité')
        self.tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=8)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        
        self.tree.pack(pady=10)
        
        # Graphique comparaison
        self.fig2, self.ax_comparison = plt.subplots(figsize=(10, 6))
        self.canvas2 = FigureCanvasTkAgg(self.fig2, master=main_frame)
        self.canvas2.get_tk_widget().pack(fill='both', expand=True, pady=10)
        
        # Données comparatives
        self.populate_comparison_table()
        
    def setup_radio_tab(self):
        main_frame = ttk.Frame(self.tab3, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        title = ttk.Label(main_frame, text="Simulation Radio Numérique (DAB)", 
                         font=('Arial', 16, 'bold'))
        title.pack(pady=10)
        
        # Sélection transmission
        radio_frame = ttk.Frame(main_frame)
        radio_frame.pack(pady=10)
        
        ttk.Radiobutton(radio_frame, text="DAB (QPSK)", 
                       variable=self.transmission_type, 
                       value='dab').pack(side='left', padx=20)
      
        
        # Boutons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text="Simuler DAB", 
                  command=self.simulate_dab).pack(side='left', padx=5)
       
        
        # Graphiques radio
        self.fig3, ((self.ax_radio1, self.ax_radio2), (self.ax_radio3, self.ax_radio4)) = plt.subplots(2, 2, figsize=(12, 8))
        self.canvas3 = FigureCanvasTkAgg(self.fig3, master=main_frame)
        self.canvas3.get_tk_widget().pack(fill='both', expand=True, pady=10)
        
    def setup_3d_tab(self):
        main_frame = ttk.Frame(self.tab4, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        title = ttk.Label(main_frame, text="Visualisation 3D du Processus de Codage", 
                         font=('Arial', 16, 'bold'))
        title.pack(pady=10)
        
        # Graphique 3D
        self.fig4 = plt.figure(figsize=(12, 8))
        self.ax_3d = self.fig4.add_subplot(111, projection='3d')
        self.canvas4 = FigureCanvasTkAgg(self.fig4, master=main_frame)
        self.canvas4.get_tk_widget().pack(fill='both', expand=True, pady=10)
        
        # Contrôles 3D
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(pady=10)
        
        ttk.Button(control_frame, text="Générer Visualisation 3D", 
                  command=self.generate_3d_visualization).pack(padx=5)
        ttk.Button(control_frame, text="Animer Transmission", 
                  command=self.animate_transmission).pack(padx=5)
        
    def populate_comparison_table(self):
        """Remplit le tableau comparatif"""
        comparison_data = [
            ('Hamming (7,4)', '4→7', '2 erreurs', '1 erreur', '75%', 'Faible'),
            ('Hamming (15,11)', '11→15', '2 erreurs', '1 erreur', '36%', 'Faible'),
            ('Hamming Étendu', '4→8', '3 erreurs', '1 erreur', '100%', 'Faible')
            
        
         
        ]
        
        for data in comparison_data:
            self.tree.insert('', 'end', values=data)
    
    def load_audio(self):
        filename = filedialog.askopenfilename(
            filetypes=[("Audio files", "*.wav *.mp3 *.flac"), ("All files", "*.*")]
        )
        if filename:
            try:
                data, samplerate = sf.read(filename)
                if len(data.shape) > 1:
                    data = data[:, 0]
                self.transmission.sample_rate = samplerate
                self.transmission.audio_data = data[:int(samplerate * self.transmission.duration)]
                self.audio_loaded = True
                self.update_info_tab1(f"Audio chargé: {filename}")
                self.plot_waveform()
            except Exception as e:
                messagebox.showerror("Erreur", str(e))
    
    def generate_test(self):
        t = np.linspace(0, self.transmission.duration, 
                       int(self.transmission.sample_rate * self.transmission.duration), False)
        self.transmission.audio_data = 0.5 * np.sin(2 * np.pi * 440 * t)
        self.audio_loaded = True
        self.update_info_tab1("Signal test généré (440 Hz)")
        self.plot_waveform()
    
    def plot_waveform(self):
        self.ax1.clear()
        self.ax1.plot(self.transmission.audio_data[:1000])
        self.ax1.set_title("Signal Audio Original")
        self.ax1.set_xlabel("Échantillons")
        self.ax1.set_ylabel("Amplitude")
        self.ax1.grid(True, alpha=0.3)
        self.canvas1.draw()
    
    def simulate_transmission(self):
        if not self.audio_loaded:
            messagebox.showwarning("Attention", "Chargez ou générez d'abord un signal audio.")
            return
        
        # Conversion et encodage
        audio_bits = self.transmission.audio_to_bits(self.transmission.audio_data)
        code_type = self.code_type.get()
        encoded_bits = self.transmission.encode_audio(audio_bits, code_type)
        
        # Transmission avec erreurs
        error_rate = self.error_rate.get()
        decoded_bits, transmitted_bits, error_positions = self.transmission.decode_audio(
            encoded_bits, code_type, error_rate)
        
        # Reconstruction audio
        original_audio = self.transmission.bits_to_audio(audio_bits)
        corrected_audio = self.transmission.bits_to_audio(decoded_bits[:len(audio_bits)])
        
        # Mise à jour des graphiques
        self.update_audio_graphs(audio_bits, encoded_bits, transmitted_bits, decoded_bits, error_positions)
        
        # Calcul des statistiques
        total_errors = int(len(transmitted_bits) * error_rate)
        corrected_errors = len(error_positions)
        residual_errors = np.sum(audio_bits[:len(decoded_bits)] != decoded_bits)
        
        info = f"""
        CODE: {code_type.upper()}
        Bits originaux: {len(audio_bits)}
        Bits encodés: {len(encoded_bits)} (Redondance: {len(encoded_bits)/len(audio_bits)*100:.1f}%)
        Taux d'erreur: {error_rate*100:.1f}%
        Erreurs injectées: ~{total_errors}
        Erreurs détectées/corrigées: {corrected_errors}
        Erreurs résiduelles: {residual_errors}
        Taux de correction: {min(100, corrected_errors/max(1, total_errors)*100):.1f}%
        """
        self.update_info_tab1(info)
        
        # Stockage pour lecture
        self.original_audio_norm = original_audio / np.max(np.abs(original_audio))
        self.corrected_audio_norm = corrected_audio / np.max(np.abs(corrected_audio))
    
    def update_audio_graphs(self, orig_bits, enc_bits, tx_bits, dec_bits, error_pos):
        limit = 500
        
        # Graphique 1: Bits originaux vs encodés
        self.ax1.clear()
        self.ax1.plot(orig_bits[:limit], 'b-', alpha=0.7, label='Original')
        self.ax1.plot(enc_bits[:limit*len(enc_bits)//len(orig_bits)], 'r-', alpha=0.5, label='Encodé')
        self.ax1.set_title("Bits Originaux vs Encodés")
        self.ax1.legend()
        self.ax1.grid(True, alpha=0.3)
        
        # Graphique 2: Transmission avec erreurs
        self.ax2.clear()
        self.ax2.plot(tx_bits[:limit], 'g-', alpha=0.6, label='Transmis')
        if error_pos:
            error_display = [p for p in error_pos if p < limit]
            if error_display:
                self.ax2.scatter(error_display, 
                               tx_bits[error_display], 
                               color='red', s=50, label='Erreurs')
        self.ax2.set_title("Transmission avec Erreurs")
        self.ax2.legend()
        self.ax2.grid(True, alpha=0.3)
        
        # Graphique 3: Comparaison avant/après
        self.ax3.clear()
        self.ax3.plot(orig_bits[:limit], 'b-', alpha=0.7, label='Original')
        self.ax3.plot(dec_bits[:limit], 'g-', alpha=0.5, label='Décodé')
        self.ax3.set_title("Bits Décodés/Corrigés")
        self.ax3.legend()
        self.ax3.grid(True, alpha=0.3)
        
        # Graphique 4: Histogramme des erreurs
        self.ax4.clear()
        if error_pos:
            self.ax4.hist(error_pos, bins=20, alpha=0.7, color='red')
            self.ax4.set_title("Distribution des Erreurs Détectées")
            self.ax4.set_xlabel("Position des erreurs")
            self.ax4.set_ylabel("Fréquence")
        else:
            self.ax4.text(0.5, 0.5, "Aucune erreur détectée", 
                         ha='center', va='center', transform=self.ax4.transAxes)
        self.ax4.grid(True, alpha=0.3)
        
        self.canvas1.draw()
    
    def analyze_ber_vs_snr(self):
        """Analyse BER vs SNR pour différents codes"""
        if not self.audio_loaded:
            messagebox.showinfo("Info", "Générez d'abord un signal test.")
            return
        
        audio_bits = self.transmission.audio_to_bits(self.transmission.audio_data)
        
        # Analyse pour Hamming(7,4)
        def encode_hamming(bits):
            encoded = []
            for i in range(0, len(bits), 4):
                chunk = bits[i:i+4]
                if len(chunk) == 4:
                    encoded.extend(self.transmission.hamming_7_4_encode(chunk.tolist()))
            return np.array(encoded)
        
        def decode_hamming(bits):
            decoded = []
            for i in range(0, len(bits), 7):
                chunk = bits[i:i+7]
                if len(chunk) == 7:
                    data_bits, _ = self.transmission.hamming_7_4_decode(chunk.tolist())
                    decoded.extend(data_bits)
            return np.array(decoded)
        
        results = self.transmission.calculate_ber_vs_snr(
            audio_bits[:1000], encode_hamming, decode_hamming, 
            snr_range=range(0, 21, 2), num_trials=10
        )
        
        # Affichage des résultats
        self.ax_comparison.clear()
        self.ax_comparison.semilogy(results['snr'], results['ber_uncoded'], 'r-', marker='o', 
                                   label='Sans codage', linewidth=2)
        self.ax_comparison.semilogy(results['snr'], results['ber_hamming'], 'b-', marker='s', 
                                   label='Hamming (7,4)', linewidth=2)
        self.ax_comparison.set_xlabel('SNR (dB)')
        self.ax_comparison.set_ylabel('BER (Bit Error Rate)')
        self.ax_comparison.set_title('Performance BER vs SNR')
        self.ax_comparison.legend()
        self.ax_comparison.grid(True, which='both', alpha=0.3)
        self.ax_comparison.set_ylim([1e-5, 1])
        
        self.canvas2.draw()
    
    def compare_efficiency(self):
        """Compare l'efficacité des différents codes"""
        self.ax_comparison.clear()
        
        codes = ['Hamming (7,4)', 'Hamming (15,11)', 'Hamming Étendu']
        redondance = [75, 36, 100]  # Pourcentage
        correction = [1, 1, 1]  # Capacité de correction relative
        complexite = [1, 1.5, 1.2]  # Complexité relative
        
        x = np.arange(len(codes))
        width = 0.25
        
        self.ax_comparison.bar(x - width, redondance, width, label='Redondance (%)', alpha=0.8)
        self.ax_comparison.bar(x, [c*20 for c in correction], width, label='Capacité correction (x20)', alpha=0.8)
        self.ax_comparison.bar(x + width, [c*10 for c in complexite], width, label='Complexité (x10)', alpha=0.8)
        
        self.ax_comparison.set_xlabel('Type de Code')
        self.ax_comparison.set_ylabel('Valeur')
        self.ax_comparison.set_title('Comparaison des Codes Correcteurs')
        self.ax_comparison.set_xticks(x)
        self.ax_comparison.set_xticklabels(codes, rotation=45)
        self.ax_comparison.legend()
        self.ax_comparison.grid(True, alpha=0.3)
        
        self.canvas2.draw()
    
    def simulate_dab(self):
        """Simule la transmission DAB"""
        if not self.audio_loaded:
            messagebox.showwarning("Attention", "Chargez d'abord un signal audio.")
            return
        
        audio_bits = self.transmission.audio_to_bits(self.transmission.audio_data)[:1000]
        snr_db = self.snr_value.get()
        
        demodulated_bits, symbols, noisy_symbols = self.transmission.simulate_dab_transmission(
            audio_bits, snr_db)
        
        # Graphiques DAB
        self.ax_radio1.clear()
        self.ax_radio1.scatter([s.real for s in symbols], [s.imag for s in symbols], 
                              alpha=0.5, label='Symboles idéaux')
        self.ax_radio1.scatter([s.real for s in noisy_symbols], [s.imag for s in noisy_symbols], 
                              alpha=0.3, label='Symboles bruités', color='red')
        self.ax_radio1.set_title(f'Constellation QPSK - DAB (SNR={snr_db}dB)')
        self.ax_radio1.set_xlabel('I (In-phase)')
        self.ax_radio1.set_ylabel('Q (Quadrature)')
        self.ax_radio1.legend()
        self.ax_radio1.grid(True)
        
        self.ax_radio2.clear()
        ber = np.sum(audio_bits != demodulated_bits) / len(audio_bits)
        self.ax_radio2.plot(audio_bits[:100], 'b-', label='Original')
        self.ax_radio2.plot(demodulated_bits[:100], 'r--', label='Démodulé')
        self.ax_radio2.set_title(f'Bits DAB - BER: {ber:.4f}')
        self.ax_radio2.legend()
        self.ax_radio2.grid(True)
        
        self.canvas3.draw()
    
    
    
    def generate_3d_visualization(self):
        """Génère une visualisation 3D du processus de codage"""
        self.ax_3d.clear()
        
        # Créer des données pour la visualisation
        n_points = 50
        x = np.linspace(0, 10, n_points)
        y = np.sin(x)
        
        # Représenter les bits comme des points en 3D
        bits = np.random.randint(0, 2, n_points)
        
        # Position en 3D: temps, valeur du bit, "énergie" du signal
        for i, bit in enumerate(bits):
            color = 'blue' if bit == 0 else 'red'
            size = 50 if bit == 0 else 100
            self.ax_3d.scatter(x[i], bit, y[i], c=color, s=size, alpha=0.7)
        
        # Ajouter des vecteurs représentant le codage
        for i in range(0, n_points-1, 5):
            self.ax_3d.quiver(x[i], bits[i], y[i], 
                             0.5, 0, 0.5,  # direction
                             color='green', alpha=0.5, 
                             arrow_length_ratio=0.1)
        
        self.ax_3d.set_xlabel('Temps (échantillons)')
        self.ax_3d.set_ylabel('Valeur du bit (0/1)')
        self.ax_3d.set_zlabel('Amplitude/Énergie')
        self.ax_3d.set_title('Visualisation 3D du Processus de Codage')
        
        self.canvas4.draw()
    
    def animate_transmission(self):
        """Animation de la transmission en 3D"""
        # Cette fonction pourrait être étendue pour une animation réelle
        messagebox.showinfo("Animation", 
                          "L'animation nécessiterait une implémentation plus avancée avec matplotlib.animation.\n"
                          "La visualisation 3D statique est affichée.")
    
    def update_info_tab1(self, message):
        self.info_text1.delete(1.0, tk.END)
        self.info_text1.insert(1.0, message)

def main():
    root = tk.Tk()
    
    # Style moderne
    style = ttk.Style()
    style.theme_use('clam')
    style.configure('Accent.TButton', font=('Arial', 10, 'bold'), padding=10)
    
    app = AdvancedHammingGUI(root)
    
    # Instructions
    instructions = """
    LABORATOIRE AVANCÉ DE CODAGE - HAMMING & RADIO NUMÉRIQUE
    
    Ce programme démontre:
    1. Différentes versions de Hamming (7,4), (15,11), étendu
    2. Simulation radio numérique DAB/DVB
    3. Visualisation 3D du processus
    
    Instructions:
    1. Commencez par l'onglet "Transmission Audio"
    2. Chargez ou générez un signal
    3. Testez différents codes
    4. Explorez les autres onglets pour les analyses avancées
    """
    
    messagebox.showinfo("Bienvenue au Laboratoire de Codage", instructions)
    
    root.mainloop()

if __name__ == "__main__":
    # Installation requise:
    # pip install numpy sounddevice soundfile matplotlib scipy
    main()