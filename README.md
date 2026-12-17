# Suportes impressos em 3D para Xiaomi Redmi 13C

Dois modelos, dimensionados para o **Redmi 13C** (168 × 78 × 8,09 mm, 192 g).

| | Moldura porta-retrato | Suporte simples |
|---|---|---|
| Arquivos | [`stl/moldura-redmi13c.stl`](stl/moldura-redmi13c.stl) + [`stl/tampa-camera.stl`](stl/tampa-camera.stl) | [`stl/suporte-celular-moldura.stl`](stl/suporte-celular-moldura.stl) |
| Tampa de câmera | **sim**, deslizante | não |
| Orientação | só retrato | retrato **e** paisagem |
| Tamanho | 100 × 85 × 193 mm | 110 × 85 × 72 mm |
| Filamento | ~65 g | ~56 g |

---

## 1. Moldura porta-retrato com tampa de câmera

![moldura](previa-moldura.png)

Envolve o aparelho inteiro como um porta-retrato. O celular entra **deslizando
pela abertura do topo** e apoia no fundo da moldura; para tirar, empurre a
aresta de baixo para cima pelo vão do cabo.

### A tampa da câmera frontal

![tampa](previa-tampa.png)

No friso do topo há um **furo de 20 × 7,5 mm** alinhado com a câmera da gota, e
uma **tampa que corre num trilho** na frente dele:

- **fechada** — tampa centralizada, câmera totalmente tapada;
- **aberta** — empurre a tampa ~25 mm para a direita; o furo fica livre e a
  câmera enxerga normalmente.

A tampa é segura por duas linguetas que a prendem pela frente, e o pegador
saliente com três ranhuras dá apoio ao dedo.

### Medidas

| | |
|---|---|
| Dimensões externas | 100 × 85 × 193 mm |
| Inclinação | 20° em relação à vertical |
| Bolso do aparelho | 78,6 × 168,6 × 8,6 mm (folga de 0,3 mm por lado) |
| Aba frontal | 3,5 mm nas laterais e embaixo |
| Borda superior sobre a tela | 12,6 mm (é onde ficam o furo e o trilho) |
| Janela traseira | 68 × 156 mm — libera a ilha da câmera traseira |
| Vão do cabo | 50 mm de largura, ~19 mm de altura livre sob o aparelho |
| Curso da tampa | 25 mm (fechada no centro, aberta à direita) |

### O que essa versão custa

Vale saber antes de imprimir — são consequências diretas de envolver o aparelho:

- **Só funciona em retrato.** O bolso tem o contorno do Redmi 13C; deitado o
  aparelho não entra. Para paisagem, use o suporte simples abaixo.
- **A borda de cima cobre 12,6 mm da tela.** Para tapar a câmera frontal, a
  moldura precisa passar por cima do vidro naquele ponto — não há como cobrir a
  câmera sem cobrir a faixa de status junto.
- **O alto-falante da orelha fica atrás da borda.** Chamadas no ouvido com o
  aparelho encaixado ficam abafadas; tire-o da moldura para atender.

### Montagem

1. Imprima as duas peças.
2. Encoste a tampa no **trecho da esquerda do trilho**, onde as linguetas são
   interrompidas por 26 mm, e pressione até ela assentar no canal.
3. Deslize para a direita. A partir daí ela só sai voltando àquele trecho.

Se a tampa ficar dura, passe uma lixa fina nas bordas de cima e de baixo —
a folga de projeto é de 0,2 mm por lado e impressoras com super-extrusão comem
essa margem.

### Impressão

- **Posição:** como está no STL, apoiada na base. **Sem suportes.**
- **Tampa:** deitada, face lisa no leito, pegador para cima. Sem suportes.
- **Camada:** 0,2 mm (0,15 mm na tampa)
- **Paredes:** 3 perímetros · **Preenchimento:** 15–20% na moldura, 100% na tampa
- **Material:** PLA ou PETG
- **Pontes:** o topo da janela frontal (40 mm) e o da janela traseira (44 mm)
  são vãos em ponte — deixe a ventilação no máximo. Nada que exija suporte.
- **Tempo:** 7 a 9 h a moldura, poucos minutos a tampa.

---

## 2. Suporte simples (sem tampa de câmera)

![suporte](previa.png)

O primeiro modelo: um berço inclinado que segura o aparelho pela aresta de
baixo, em **retrato ou paisagem**, com o canal folgado em 11,5 mm.

| | |
|---|---|
| Dimensões | 110 × 85 × 72 mm |
| Inclinação | 25° |
| Canal | 11,5 mm (8,09 mm do aparelho + 3,4 mm para capa fina) |
| Piso acima da mesa | 18 mm |
| Vão do cabo | 50 mm, liberando USB-C e alto-falante inferior |

Imprime na posição do STL, sem suportes, 0,2 mm de camada, 15–20% de
preenchimento.

---

## Acabamento

Cole pés de feltro ou um retângulo de EVA sob a base dos dois modelos: não
risca a mesa e impede que escorreguem quando você toca na tela.

## Como foram gerados

`gerar_moldura.py` e `gerar_suporte.py` constroem a geometria com Python
(trimesh + manifold3d). Você não precisa deles para imprimir — ficam no
repositório como registro, caso queira mexer em alguma medida:

```bash
pip install trimesh manifold3d shapely mapbox_earcut numpy scipy rtree
python3 gerar_moldura.py
python3 gerar_suporte.py
```

Os parâmetros estão todos no bloco do topo de cada arquivo.
