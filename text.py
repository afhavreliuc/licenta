import heapq
from collections import Counter
import math

def entropia(hist):
    simb_total = sum(hist.values())
    entropie = 0
    for frec in hist.values():
        prob = frec / simb_total
        entropie -= prob * math.log2(prob)
    return entropie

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

def comprimare(text, cod_huff):
    text_comprimat = ""
    simbol_in_cod = {simbol: cod for simbol, cod in cod_huff}
    for char in text:
        text_comprimat += simbol_in_cod[char]
    return text_comprimat

def lungimea_medie(cod_huff, hist):
    simb_total = sum(hist.values())
    lungime_medie = 0
    for simbol, cod in cod_huff:
        prob = hist[simbol] / simb_total
        lungime_medie += prob * len(cod)
    return lungime_medie

def decomprimare(text_comprimat, cod_huff):
    simbol_in_cod = {cod: simbol for simbol, cod in cod_huff}
    cod = ""
    text_decomprimat = bytearray()
    
    for bit in text_comprimat:
        cod += bit
        if cod in simbol_in_cod:
            text_decomprimat.append(simbol_in_cod[cod])
            cod = ""
    
    return bytes(text_decomprimat)

file_path = '/Users/andrei/Downloads/Lorem_ipsum.pdf'
with open(file_path, 'rb') as file:
    text = file.read()

hist = Counter(text)

cod_huff = arborele_huffman(hist)

entropie = entropia(hist)
print(f'Entropia textului: {entropie}')

lungime_medie = lungimea_medie(cod_huff, hist)
print(f'Lungimea medie a codurilor Huffman: {lungime_medie}')

text_comprimat = comprimare(text, cod_huff)
text_path = 'file_comprimat.huff'
with open(text_path, 'w', encoding='utf-8') as file_comprimat:
    file_comprimat.write(text_comprimat)
print(f'Textul comprimat a fost scris în: {text_path}')

text_decomprimat = decomprimare(text_comprimat, cod_huff)
print(f'Textul decompresat este identic cu originalul: {text_decomprimat == text}')

