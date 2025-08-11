import wave
import heapq
from collections import Counter
import math

def arborele_huffman(hist):
    heap = [[frec, [simbol, ""]] for simbol, frec in hist.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        lo = heapq.heappop(heap)
        hi = heapq.heappop(heap)
        for per in lo[1:]:
            per[1] = '0' + per[1]
        for per in hi[1:]:
            per[1] = '1' + per[1]
        heapq.heappush(heap, [lo[0] + hi[0]] + lo[1:] + hi[1:])
    return sorted(heapq.heappop(heap)[1:], key=lambda p: (len(p[-1]), p))

def comprimare(audio, cod_huff):
    audio_comprimat = ""
    simbol_in_cod = {simbol: cod for simbol, cod in cod_huff}
    for frame in audio:
        audio_comprimat += simbol_in_cod[frame]
    return audio_comprimat

def decomprimare(audio_comprimat, cod_huff):
    simbol_in_cod = {cod: simbol for simbol, cod in cod_huff}
    audio_decomprimat = []
    cod = ""
    for bit in audio_comprimat:
        cod += bit
        if cod in simbol_in_cod:
            audio_decomprimat.append(simbol_in_cod[cod])
            cod = ""
    return audio_decomprimat

def lungimea_medie(cod_huff, hist):
    simb_total = sum(hist.values())
    lungime_medie = 0
    for simbol, cod in cod_huff:
        prob = hist[simbol] / simb_total
        lungime_medie += prob * len(cod)
    return lungime_medie

def entropia(hist):
    simb_total = sum(hist.values())
    entropie = 0
    for frec in hist.values():
        prob = frec / simb_total
        entropie -= prob * math.log2(prob)
    return entropie

def read_audio_file(file_path):
    with wave.open(file_path, 'rb') as wav_file:
        n_channels = wav_file.getnchannels()
        n_frames = wav_file.getnframes()
        frame = wav_file.readframes(n_frames * n_channels)
        return list(frame)

def save_file_comprimat(data_comprimat, file_path):
    with open(file_path, 'w', encoding='utf-8') as audio_comprimat:
        audio_comprimat.write(data_comprimat)

audio = '/Users/andrei/Downloads/BabyElephantWalk60.wav'

audio_data = read_audio_file(audio)
hist = Counter(audio_data)

cod_huffman = arborele_huffman(hist)

entropie = entropia(hist)
print(f'Entropia datelor audio: {entropie}')

lungime_medie = lungimea_medie(cod_huffman, hist)
print(f'Lungimea medie a codurilor Huffman: {lungime_medie}')

audio_comprimat = comprimare(audio_data, cod_huffman)
audio_path = 'audio_comprimat.huff'
save_file_comprimat(audio_comprimat, audio_path)
print(f'Datele audio comprimate au fost salvate în: {audio_path}')

audio_decomprimat = decomprimare(audio_comprimat, cod_huffman)
print(f'Datele audio decompresate sunt identice cu originalul: {audio_decomprimat == audio_data}')
