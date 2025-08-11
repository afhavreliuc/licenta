import numpy as np
from PIL import Image
from collections import Counter
import heapq

def entropia(img):
    hist = Counter(img.ravel())
    pixeli = img.size
    entropie = 0
    for frec in hist.values():
        prob = frec / pixeli
        entropie -= prob * np.log2(prob)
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

def comprimare(img, cod_huff):
    img_comprimat = ""
    simbol_in_cod = {simbol: cod for simbol, cod in cod_huff}
    for pixel in img.ravel():
        img_comprimat += simbol_in_cod[pixel]
    return img_comprimat

def decomprimarea(img_comprimat, cod_huff):
    cod_la_simbol = {cod: simbol for simbol, cod in cod_huff}
    img_decomprimat = []
    cod = ""
    for bit in img_comprimat:
        cod += bit
        if cod in cod_la_simbol:
            img_decomprimat.append(cod_la_simbol[cod])
            cod = ""
    return img_decomprimat


def lungimea_medie(cod_huff, hist):
    pixeli = sum(hist.values())
    lungime_medie = 0
    for simbol, cod in cod_huff:
        prob = hist[simbol] / pixeli
        lungime_medie += prob * len(cod)
    return lungime_medie

path_img = '/Users/andrei/Desktop/Screenshot 2024-06-26 at 22.43.07.png'
img = Image.open(path_img).convert('L')
np_img = np.array(img)

hist = Counter(np_img.ravel())
cod_huff = arborele_huffman(hist)

img_coprimata = comprimare(np_img, cod_huff)

img_decodata = decomprimarea(img_coprimata, cod_huff)
img_decodata_np = np.array(img_decodata).reshape(np_img.shape)
img_decodata_pil = Image.fromarray(img_decodata_np)
img_decodata_pil.show()

entropie = entropia(np_img)
print(f'Entropia imaginii: {entropie}')

lungime_medie = lungimea_medie(cod_huff, hist)
print(f'Lungimea medie a codurilor Huffman: {lungime_medie}')