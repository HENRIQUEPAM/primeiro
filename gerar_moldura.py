"""
Moldura porta-retrato de mesa para Xiaomi Redmi 13C (168 x 78 x 8,09 mm),
com tampa deslizante sobre a camera frontal.

Gera dois STLs:
  stl/moldura-redmi13c.stl  - corpo (moldura + base), 1 peca
  stl/tampa-camera.stl      - tampa deslizante, encaixa no trilho apos imprimir

Referencial do mundo: X = largura (0 no centro), Y = profundidade (0 na frente
da base), Z = altura (0 na mesa).

Referencial local da moldura (transformado por M_INC):
  x = largura, y = profundidade a partir da face frontal (cresce para tras),
  z = altura medida ao longo do plano inclinado, 0 na base da moldura.
"""
import numpy as np
import trimesh
from shapely.geometry import box as sbox, Polygon
from trimesh.creation import box, extrude_polygon
from trimesh.transformations import rotation_matrix, translation_matrix

# ============================================================== parametros
ANG = np.radians(20.0)              # inclinacao da moldura (da vertical)
SIN, COS = np.sin(ANG), np.cos(ANG)
TAN = SIN / COS

Y_F0 = 7.0                          # Y da face frontal da moldura, na sua base
Z_F0 = 18.0                         # altura da base da moldura acima da mesa

# --- aparelho e bolso
W_PH, H_PH, T_PH = 78.0, 168.0, 8.09        # Redmi 13C
WP, HP, TP = W_PH + 0.6, H_PH + 0.6, 8.6    # bolso com folga

PAREDE = 3.5                        # parede lateral/inferior em volta do bolso
T_LIP = 1.8                         # espessura da aba frontal (frente da moldura)
T_BACK = 2.5                        # espessura do fundo
LIP_W = 3.5                         # quanto a aba cobre do vidro (lados e baixo)

XP, XO = WP / 2, WP / 2 + PAREDE                    # 39.3 / 42.8
Y_L0, Y_L1 = 0.0, T_LIP                             # aba frontal
Y_P0, Y_P1 = T_LIP, T_LIP + TP                      # bolso
Y_B0, Y_B1 = Y_P1, Y_P1 + T_BACK                    # fundo
Y_VIDRO = Y_P1 - T_PH                               # plano do vidro = 2.31

Z_P0 = PAREDE                                       # base do bolso = 3.5
Z_P1 = Z_P0 + HP                                    # topo do aparelho = 172.1
Z_TOP = Z_P1 + 14.0                                 # topo da moldura = 186.1

# --- aberturas
ABE_X, ABE_Z0, ABE_Z1, ABE_R = XP - LIP_W, Z_P0 + LIP_W, 159.3, 16.0
JAN_X, JAN_Z0, JAN_Z1, JAN_R = 34.0, 14.0, 170.0, 12.0      # janela traseira
CABO_X, CABO_Z = 25.0, 7.5                                  # vao do cabo

# --- trilho da tampa (friso saliente na frente da moldura)
FR_Y, FR_Z0, FR_Z1 = -3.5, 159.3, 174.1             # friso
CA_Y0, CA_Y1 = -2.8, 0.1                            # canal (profundo)
CA_Z0, CA_Z1 = 161.8, 171.6
BO_Z0, BO_Z1 = 162.8, 170.6                         # boca (entre as linguetas)
CA_X = 40.0                                         # extensao do canal
INS_X0, INS_X1 = -40.0, -14.0                       # trecho de encaixe da tampa

# --- furo da camera frontal (notch gota, centro ~6 mm abaixo do topo)
CAM_X, CAM_Z0, CAM_Z1, CAM_R = 10.0, 163.0, 170.5, 3.5

# --- tampa
TP_X, TP_Y0, TP_Y1, TP_Z0, TP_Z1 = 13.0, -2.6, -0.2, 162.0, 171.4
PEG_X, PEG_Y, PEG_Z0, PEG_Z1 = 4.0, -4.6, 164.2, 169.2      # pegador

# --- base e nervuras
W_BASE, D_BASE, T_BASE, R_BASE = 100.0, 85.0, 5.0, 5.0
T_FIN, Z_FIN = 12.0, 80.0

M_INC = translation_matrix([0, Y_F0, Z_F0]) @ rotation_matrix(-ANG, [1, 0, 0])


def caixa(x0, x1, y0, y1, z0, z1, M=None):
    b = box(extents=[x1 - x0, y1 - y0, z1 - z0])
    b.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
    if M is not None:
        b.apply_transform(M)
    return b


def placa(x0, x1, z0, z1, r, y0, y1, M=None):
    """Retangulo de cantos arredondados no plano xz, extrudado em y."""
    poly = sbox(x0 + r, z0 + r, x1 - r, z1 - r).buffer(r, resolution=16)
    m = extrude_polygon(poly, y1 - y0)
    # (px,py,pz) -> (px, pz+y0, py): plano do perfil vai para xz, extrusao em y
    T = np.array([[1, 0, 0, 0],
                  [0, 0, 1, y0],
                  [0, 1, 0, 0],
                  [0, 0, 0, 1]], dtype=float)
    m.apply_transform(T)
    if M is not None:
        m.apply_transform(M)
    return m


def uni(ms):
    return trimesh.boolean.union(ms, engine='manifold')


def dif(ms):
    return trimesh.boolean.difference(ms, engine='manifold')


# ======================================================= corpo da moldura
corpo = caixa(-XO, XO, Y_L0, Y_B1, 0.0, Z_P1, M_INC)                 # bloco
lado_e = caixa(-XO, -XP, Y_L0, Y_B1, Z_P1, Z_TOP, M_INC)             # paredes
lado_d = caixa(XP, XO, Y_L0, Y_B1, Z_P1, Z_TOP, M_INC)               # acima do
frente = caixa(-XO, XO, Y_L0, Y_L1, Z_P1, Z_TOP, M_INC)              # aparelho
fundo = caixa(-XO, XO, Y_B0, Y_B1, Z_P1, Z_TOP, M_INC)
friso = caixa(-XO, XO, FR_Y, Y_L0, FR_Z0, FR_Z1, M_INC)              # trilho

# ---------------------------------------------------------------- plinto
plinto_bruto = caixa(-XO, XO, Y_L0, Y_B1, -45.0, 0.2, M_INC)
plinto = trimesh.boolean.intersection(
    [plinto_bruto, caixa(-300, 300, -100, 300, 0, Z_F0)], engine='manifold')

# ------------------------------------------------------------------ base
base_poly = sbox(-W_BASE / 2 + R_BASE, R_BASE,
                 W_BASE / 2 - R_BASE, D_BASE - R_BASE).buffer(R_BASE, resolution=16)
base = extrude_polygon(base_poly, T_BASE)

# -------------------------------------------------------------- nervuras
y_back = Y_F0 + Y_B1 * COS                       # Y do fundo na base da moldura
z_back = Z_F0 - Y_B1 * SIN                       # Z correspondente
y_de_z = lambda Z: y_back + (Z - z_back) * TAN
OV = 0.8
fin = extrude_polygon(Polygon([(y_de_z(3.0) - OV, 3.0),
                               (D_BASE, 3.0),
                               (y_de_z(Z_FIN) - OV, Z_FIN)]), T_FIN)
fin.apply_transform(np.array([[0, 0, 1, 0],
                              [1, 0, 0, 0],
                              [0, 1, 0, 0],
                              [0, 0, 0, 1]], dtype=float))
fin_e = fin.copy(); fin_e.apply_translation([-XO, 0, 0])
fin_d = fin.copy(); fin_d.apply_translation([XO - T_FIN, 0, 0])

solido = uni([corpo, lado_e, lado_d, frente, fundo, friso,
              plinto, base, fin_e, fin_d])

# =========================================================== subtracoes
bolso = caixa(-XP, XP, Y_P0, Y_P1, Z_P0, Z_TOP + 20, M_INC)
abertura = placa(-ABE_X, ABE_X, ABE_Z0, ABE_Z1, ABE_R, -20.0, Y_P0 + 0.01, M_INC)
janela = placa(-JAN_X, JAN_X, JAN_Z0, JAN_Z1, JAN_R, Y_B0 - 0.01, 20.0, M_INC)
camera = placa(-CAM_X, CAM_X, CAM_Z0, CAM_Z1, CAM_R, -0.2, Y_P0 + 0.2, M_INC)
cabo = caixa(-CABO_X, CABO_X, -20.0, Y_B1 + 0.6, -45.0, CABO_Z, M_INC)

canal = caixa(-CA_X, CA_X, CA_Y0, CA_Y1, CA_Z0, CA_Z1, M_INC)
boca = caixa(-CA_X, CA_X, FR_Y - 0.1, CA_Y0, BO_Z0, BO_Z1, M_INC)
encaixe = caixa(INS_X0, INS_X1, FR_Y - 0.1, CA_Y0, CA_Z0, CA_Z1, M_INC)

apara_y = caixa(-300, 300, -100, 0, -100, 400)
apara_z = caixa(-300, 300, -100, 300, -100, 0)

moldura = dif([solido, bolso, abertura, janela, camera, cabo,
               canal, boca, encaixe, apara_y, apara_z])
moldura.merge_vertices()

# ============================================================== a tampa
tampa = uni([caixa(-TP_X, TP_X, TP_Y0, TP_Y1, TP_Z0, TP_Z1, M_INC),
             caixa(-PEG_X, PEG_X, PEG_Y, TP_Y0, PEG_Z0, PEG_Z1, M_INC)])
# ranhuras de atrito no pegador
sulcos = [caixa(-PEG_X - 0.1, PEG_X + 0.1, PEG_Y - 0.1, PEG_Y + 0.5,
                z, z + 0.8, M_INC) for z in (165.2, 166.6, 168.0)]
tampa = dif([tampa] + sulcos)
tampa.merge_vertices()

# a tampa e exportada deitada, face de tras no leito de impressao
deitada = tampa.copy()
deitada.apply_transform(np.linalg.inv(M_INC))                 # volta ao local
deitada.apply_transform(rotation_matrix(-np.pi / 2, [1, 0, 0]))
deitada.apply_translation(-deitada.bounds[0])

for nome, m in (("moldura", moldura), ("tampa", tampa)):
    assert m.is_watertight and m.body_count == 1, f"{nome}: malha invalida"

print("moldura: estanque=%s corpos=%d volume=%.0f cm3 bbox=%s"
      % (moldura.is_watertight, moldura.body_count, moldura.volume / 1000,
         np.round(moldura.bounds[1] - moldura.bounds[0], 1)))
print("tampa  : estanque=%s corpos=%d volume=%.1f cm3 bbox=%s"
      % (tampa.is_watertight, tampa.body_count, tampa.volume / 1000,
         np.round(deitada.bounds[1] - deitada.bounds[0], 1)))

moldura.export('/home/user/primeiro/stl/moldura-redmi13c.stl')
deitada.export('/home/user/primeiro/stl/tampa-camera.stl')
